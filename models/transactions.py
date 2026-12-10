from database.database import create_connection


class Transaction:

    @staticmethod
    def create_income(amount, date, description, account_id, category_id):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO transactions
            (type, amount, date, description, account_id, category_id)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "Income",
            amount,
            date,
            description,
            account_id,
            category_id
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def create_expense(amount, date, description, account_id, category_id):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO transactions
            (type, amount, date, description, account_id, category_id)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "Expense",
            amount,
            date,
            description,
            account_id,
            category_id
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def create_transfer(amount, date, description,from_account_id, to_account_id):

        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO transactions
            (type, amount, date, description,
             from_account_id, to_account_id)
            VALUES (?, ?, ?, ?, ?, ?)""", (
            "Transfer",
            amount,
            date,
            description,
            from_account_id,
            to_account_id
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def get_all_transactions():
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                t.*,
                a.name AS account_name,
                fa.name AS from_account_name,
                ta.name AS to_account_name,
                c.name AS category_name

            FROM transactions t

            LEFT JOIN accounts a
                ON t.account_id = a.id

            LEFT JOIN accounts fa
                ON t.from_account_id = fa.id

            LEFT JOIN accounts ta
                ON t.to_account_id = ta.id

            LEFT JOIN categories c
                ON t.category_id = c.id

            ORDER BY t.date DESC, t.id DESC
        """)

        transactions = cursor.fetchall()
        conn.close()

        return transactions
    @staticmethod
    def delete_transaction(transaction_id):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM transactions WHERE id = ?",
            (transaction_id,)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def update_income(transaction_id, amount, date, description,
                    account_id, category_id):

        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE transactions
            SET type = 'Income',
                amount = ?,
                date = ?,
                description = ?,
                account_id = ?,
                category_id = ?,
                from_account_id = NULL,
                to_account_id = NULL
            WHERE id = ?
        """, (
            amount,
            date,
            description,
            account_id,
            category_id,
            transaction_id
        ))

        conn.commit()
        conn.close()
    @staticmethod
    def update_expense(transaction_id, amount, date, description,
                    account_id, category_id):

        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE transactions
            SET type = 'Expense',
                amount = ?,
                date = ?,
                description = ?,
                account_id = ?,
                category_id = ?,
                from_account_id = NULL,
                to_account_id = NULL
            WHERE id = ?
        """, (
            amount,
            date,
            description,
            account_id,
            category_id,
            transaction_id
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def update_transfer(transaction_id, amount, date, description,
                        from_account_id, to_account_id):

        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE transactions
            SET type = 'Transfer',
                amount = ?,
                date = ?,
                description = ?,
                account_id = NULL,
                category_id = NULL,
                from_account_id = ?,
                to_account_id = ?
            WHERE id = ?
        """, (
            amount,
            date,
            description,
            from_account_id,
            to_account_id,
            transaction_id
        ))

        conn.commit()
        conn.close()
    @staticmethod
    def get_monthly_income(month):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0)
            FROM transactions
            WHERE type = 'Income'
            AND substr(date, 1, 7) = ?
        """, (month,))

        income = cursor.fetchone()[0]

        conn.close()

        return income
    @staticmethod
    def get_monthly_expenses(month):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0)
            FROM transactions
            WHERE type = 'Expense'
            AND substr(date, 1, 7) = ?
        """, (month,))

        expenses = cursor.fetchone()[0]

        conn.close()

        return expenses
    @staticmethod
    def get_recent_transactions(limit=5):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                t.*,
                a.name AS account_name,
                fa.name AS from_account_name,
                ta.name AS to_account_name,
                c.name AS category_name

            FROM transactions t

            LEFT JOIN accounts a
                ON t.account_id = a.id

            LEFT JOIN accounts fa
                ON t.from_account_id = fa.id

            LEFT JOIN accounts ta
                ON t.to_account_id = ta.id

            LEFT JOIN categories c
                ON t.category_id = c.id

            ORDER BY t.date DESC, t.id DESC
            LIMIT ?
        """, (limit,))

        transactions = cursor.fetchall()
        conn.close()

        return transactions
    @staticmethod
    def get_expenses_by_category(month):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                c.name AS category_name,
                SUM(t.amount) AS total
            FROM transactions t
            JOIN categories c
                ON t.category_id = c.id
            WHERE t.type = 'Expense'
            AND substr(t.date, 1, 7) = ?
            GROUP BY c.id, c.name
            ORDER BY total DESC
        """, (month,))

        expenses = cursor.fetchall()

        conn.close()
        return expenses
    @staticmethod
    def get_monthly_income_expense(month):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                type,
                SUM(amount) AS total
            FROM transactions
            WHERE type IN ('Income', 'Expense')
            AND substr(date, 1, 7) = ?
            GROUP BY type
        """, (month,))

        result = cursor.fetchall()

        conn.close()
        return result