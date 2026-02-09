from db_handler import get_connection

def add_product(product):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO products (id, name, quantity, price) VALUES (?, ?, ?, ?)",
            (product["id"], product["name"], product["quantity"], product["price"])
        )
        conn.commit()
    except:
        print("Product ID already exists!")
    finally:
        conn.close()

def get_all_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    conn.close()

    return rows

def update_product(product_id, quantity, price):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE products SET quantity=?, price=? WHERE id=?",
        (quantity, price, product_id)
    )

    if cursor.rowcount == 0:
        print("Product not found")
    else:
        conn.commit()

    conn.close()

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM products WHERE id=?", (product_id,))

    if cursor.rowcount == 0:
        print("Product not found")
    else:
        conn.commit()

    conn.close()

def search_product(name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE name LIKE ?",
        (f"%{name}%",)
    )

    results = cursor.fetchall()
    conn.close()
    return results
