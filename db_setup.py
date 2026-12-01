
from database.db_connection import get_connection


def create_tables():

    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    try:
        cursor = connection.cursor()

        # CUSTOMERS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)

        # PRODUCTS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL DEFAULT 0,
                description TEXT,
                image TEXT
            )
        """)

        # ORDERS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                order_date TEXT NOT NULL,
                total_amount REAL NOT NULL,
                payment_method TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                address TEXT,
                FOREIGN KEY (customer_id)
                    REFERENCES customers(customer_id)
            )
        """)

        # Add address column to existing databases
        cursor.execute("PRAGMA table_info(orders)")
        columns = [column["name"] for column in cursor.fetchall()]

        if "address" not in columns:
            cursor.execute("""
                ALTER TABLE orders
                ADD COLUMN address TEXT
            """)

            print("Delivery address column added successfully.")

        # ORDER ITEMS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS order_items (
                item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL,
                FOREIGN KEY (order_id)
                    REFERENCES orders(order_id),
                FOREIGN KEY (product_id)
                    REFERENCES products(product_id)
            )
        """)

        connection.commit()
        print("Database tables created/updated successfully! 🌸")

    except Exception as error:
        connection.rollback()
        print("Database setup error:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    create_tables()
