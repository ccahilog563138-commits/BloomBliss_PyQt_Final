
from datetime import datetime
from database.db_connection import get_connection


class Order:

    @staticmethod
    def create_order(customer_id, address, payment_method, items, total):

        if not customer_id:
            raise ValueError("A valid customer account is required.")

        if not address.strip():
            raise ValueError("Delivery address is required.")

        if not items:
            raise ValueError("Cannot save an empty order.")

        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        try:
            cursor = connection.cursor()

            order_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # INSERT MAIN ORDER
            cursor.execute("""
                INSERT INTO orders (
                    customer_id,
                    order_date,
                    total_amount,
                    payment_method,
                    status,
                    address
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                customer_id,
                order_date,
                total,
                payment_method,
                "Confirmed",
                address
            ))

            order_id = cursor.lastrowid

            # INSERT ORDER ITEMS
            for item in items:

                if not item.get("product_id"):
                    raise ValueError("A product ID is missing.")

                if int(item["quantity"]) <= 0:
                    raise ValueError("Invalid product quantity.")

                cursor.execute("""
                    INSERT INTO order_items (
                        order_id,
                        product_id,
                        quantity,
                        price
                    )
                    VALUES (?, ?, ?, ?)
                """, (
                    order_id,
                    item["product_id"],
                    item["quantity"],
                    item["price"]
                ))

            # SAVE ALL CHANGES
            connection.commit()

            return order_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()
@staticmethod
def delete_order(order_id):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM order_items WHERE order_id = ?",
            (order_id,)
        )

        cursor.execute(
            "DELETE FROM orders WHERE order_id = ?",
            (order_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    except Exception as error:
        connection.rollback()
        print("Delete order error:", error)
        return False

    finally:
        connection.close()