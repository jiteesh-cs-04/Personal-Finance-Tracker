from database.database import create_connection


class Category:

    @staticmethod
    def create_category(name, category_type):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO categories (name, type)
            VALUES (?, ?)
            """,
            (name, category_type)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def get_all_categories():
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM categories")
        categories = cursor.fetchall()

        conn.close()

        return categories

    @staticmethod
    def delete_category(category_id):
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute("""
        SELECT COUNT(*)
        FROM transactions
        WHERE category_id = ?
        """, (category_id,))

        transaction_count = cursor.fetchone()[0]

        if transaction_count > 0:
            conn.close()
            return False

        cursor.execute(
            "DELETE FROM categories WHERE id = ?",
            (category_id,)
        )

        conn.commit()
        conn.close()
        return True
    
    @staticmethod
    def update_category(category_id, name, category_type):
        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE categories
            SET name = ?, type = ?
            WHERE id = ?
        """, (name, category_type, category_id))

        conn.commit()
        conn.close()