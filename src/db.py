import sqlite3


def connect():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE products (name TEXT, price REAL)")
    conn.executemany("INSERT INTO products VALUES (?, ?)",
                     [("keyboard", 49.99), ("mouse", 19.99)])
    return conn


def search_products(conn, term):
    # Deliberately unsafe, for the scanners to find
    query = f"SELECT name, price FROM products WHERE name LIKE '%{term}%'"
    return conn.execute(query).fetchall()
