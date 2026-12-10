import sqlite3 

Database = "finance.db"
def create_connection():
    conn = None
    try:
        conn = sqlite3.connect(Database)
        conn.row_factory = sqlite3.Row  #Changes row objects from plain tuples (row[0],row[1],...) to sqlite3.Row instances so u can access columns by name (row['column_name']) or index (row[0])
        conn.execute("PRAGMA foreign_keys = ON")  #Enables foreign key support in SQLite
    except sqlite3.Error as e:
        print(f"The error '{e}' occurred")
    return conn

def create_tables():
    conn=create_connection()
    cur=conn.cursor()
    cur.execute(""" create table if not exists accounts(
                id integer primary key autoincrement,
                name text not null,
                type text not null,
                opening_balance real not null default 0,
                created_at text not null default current_timestamp)
                """)
    cur.execute("""create table if not exists categories(
                id integer primary key autoincrement,
                name text not null,
                type text not null,
                created_at text not null default current_timestamp)""")
    cur.execute("""create table if not exists transactions(
                id integer primary key autoincrement,
                type text not null,
                amount real not null,
                date text not null,
                description text default 'not specified',
                account_id integer,
                from_account_id integer,
                to_account_id integer,
                category_id integer,
                created_at text not null default current_timestamp,
                foreign key (account_id) references accounts(id),
                foreign key (from_account_id) references accounts(id),
                foreign key (to_account_id) references accounts(id),
                foreign key (category_id) references categories(id))
                """)
    cur.execute("""CREATE TABLE IF NOT EXISTS budgets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category_id INTEGER NOT NULL,
                    month TEXT NOT NULL,
                    limit_amount REAL NOT NULL,
                    FOREIGN KEY (category_id) REFERENCES categories(id))
            """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("Database and tables created successfully.")