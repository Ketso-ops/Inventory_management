import sqlite3



DB_NAME = "inventory.db"



def create_table():

    conn = sqlite3.connect(DB_NAME)

    c = conn.cursor()

    c.execute('''

        CREATE TABLE IF NOT EXISTS products (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            quantity INTEGER NOT NULL,

            price REAL NOT NULL

        )

    ''')

    conn.commit()

    conn.close()



def add_product(name, quantity, price):

    conn = sqlite3.connect(DB_NAME)

    c = conn.cursor()

    c.execute("INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)",

              (name, quantity, price))

    conn.commit()

    conn.close()



def update_product(product_id, name=None, quantity=None, price=None):

    conn = sqlite3.connect(DB_NAME)

    c = conn.cursor()

    if name:

        c.execute("UPDATE products SET name=? WHERE id=?", (name, product_id))

    if quantity is not None:

        c.execute("UPDATE products SET quantity=? WHERE id=?", (quantity, product_id))

    if price is not None:

        c.execute("UPDATE products SET price=? WHERE id=?", (price, product_id))

    conn.commit()

    conn.close()



def delete_product(product_id):

    conn = sqlite3.connect(DB_NAME)

    c = conn.cursor()

    c.execute("DELETE FROM products WHERE id=?", (product_id,))

    conn.commit()

    conn.close()



def list_products():

    conn = sqlite3.connect(DB_NAME)

    c = conn.cursor()

    c.execute("SELECT * FROM products")

    products = c.fetchall()

    conn.close()

    return products