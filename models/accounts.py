from database.database import create_connection    

class Account:
    def __init__(self,account_name, account_type, opening_balance):
        self.account_name = account_name
        self.account_type = account_type
        self.balance = opening_balance

    @staticmethod
    def create_account(account_name, account_type, opening_balance):
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO accounts (name,type, opening_balance) VALUES (?, ?, ?)",
            (account_name, account_type, opening_balance)
        )
        conn.commit()
        conn.close()

    @staticmethod
    def get_all_accounts():
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM accounts")
        accounts = cursor.fetchall()
        conn.close()
        return accounts
    @staticmethod
    def delete_account(account_id):
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("""
        SELECT COUNT(*)
        FROM transactions
        WHERE account_id = ?
           OR from_account_id = ?
           OR to_account_id = ?
        """, (account_id, account_id, account_id))

        transaction_count = cursor.fetchone()[0]

        if transaction_count > 0:
            conn.close()
            return False

        cursor.execute(
            "DELETE FROM accounts WHERE id = ?",
            (account_id,)
        )

        conn.commit()
        conn.close()
        return True
    
    @staticmethod
    def update_account(account_id, account_name, account_type, opening_balance):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE accounts
            SET name = ?, type = ?, opening_balance = ?
            WHERE id = ?
        """, (account_name, account_type, opening_balance, account_id))

        conn.commit()
        conn.close()
    @staticmethod
    def get_total_balance():
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM accounts")
        accounts = cursor.fetchall()

        total = 0

        for account in accounts:
            total += Account.get_current_balance(account["id"])

        conn.close()

        return total
    @staticmethod
    def get_current_balance(account_id):
        conn = create_connection()
        cursor = conn.cursor()

        # Get opening balance
        cursor.execute("""
            SELECT opening_balance
            FROM accounts
            WHERE id = ?
        """, (account_id,))

        account = cursor.fetchone()

        if account is None:
            conn.close()
            return None

        opening_balance = account["opening_balance"]

        # Calculate transaction effects
        cursor.execute("""
            SELECT
                COALESCE(SUM(
                    CASE WHEN type = 'Income'
                        AND account_id = ?
                        THEN amount ELSE 0 END
                ), 0) AS income,

                COALESCE(SUM(
                    CASE WHEN type = 'Expense'
                        AND account_id = ?
                        THEN amount ELSE 0 END
                ), 0) AS expense,

                COALESCE(SUM(
                    CASE WHEN type = 'Transfer'
                        AND from_account_id = ?
                        THEN amount ELSE 0 END
                ), 0) AS transfer_out,

                COALESCE(SUM(
                    CASE WHEN type = 'Transfer'
                        AND to_account_id = ?
                        THEN amount ELSE 0 END
                ), 0) AS transfer_in

            FROM transactions
        """, (account_id, account_id, account_id, account_id))

        result = cursor.fetchone()

        balance = (
            opening_balance
            + result["income"]
            - result["expense"]
            - result["transfer_out"]
            + result["transfer_in"]
        )

        conn.close()

        return balance