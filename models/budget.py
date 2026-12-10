from database.database import create_connection


class Budget:

    @staticmethod
    def create_budget(category_id, month, limit_amount):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO budgets
            (category_id, month, limit_amount)
            VALUES (?, ?, ?)
        """, (category_id, month, limit_amount))

        conn.commit()
        conn.close()
    @staticmethod
    def get_all_budgets():
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                b.*,
                c.name AS category_name
            FROM budgets b
            JOIN categories c
                ON b.category_id = c.id
            ORDER BY b.month DESC, b.id DESC
        """)

        budgets = cursor.fetchall()

        conn.close()
        return budgets
    @staticmethod
    def update_budget(budget_id, category_id, month, limit_amount):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE budgets
            SET category_id = ?,
                month = ?,
                limit_amount = ?
            WHERE id = ?
        """, (category_id, month, limit_amount, budget_id))

        conn.commit()
        conn.close()
    @staticmethod
    def delete_budget(budget_id):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM budgets WHERE id = ?",
            (budget_id,)
        )

        conn.commit()
        conn.close()
    @staticmethod
    def get_actual_spending(category_id, month):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0)
            FROM transactions
            WHERE type = 'Expense'
            AND category_id = ?
            AND substr(date, 1, 7) = ?
        """, (category_id, month))

        actual = cursor.fetchone()[0]

        conn.close()
        return actual
    @staticmethod
    def get_budget_vs_actual(month):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                b.category_id,
                c.name AS category_name,
                b.limit_amount,
                COALESCE(SUM(
                    CASE
                        WHEN t.type = 'Expense'
                        AND substr(t.date, 1, 7) = ?
                        THEN t.amount
                        ELSE 0
                    END
                ), 0) AS actual

            FROM budgets b

            JOIN categories c
                ON b.category_id = c.id

            LEFT JOIN transactions t
                ON t.category_id = b.category_id

            WHERE b.month = ?

            GROUP BY
                b.id,
                b.category_id,
                c.name,
                b.limit_amount

            ORDER BY c.name
        """, (month, month))

        result = cursor.fetchall()

        conn.close()
        return result