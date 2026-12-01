
from database.db_connection import get_connection


class Product:

    # ==========================================
    # DEFAULT PRODUCTS
    # ==========================================

    @staticmethod
    def seed_defaults():

        connection = get_connection()

        if connection is None:
            return

        try:
            cursor = connection.cursor()

            products = [
                (
                    "Rose Bouquet",
                    "Roses",
                    350.00,
                    10,
                    "A beautiful bouquet of red roses.",
                    "assets/images/rose.jpg"
                ),
                (
                    "Tulip Bouquet",
                    "Tulips",
                    280.00,
                    8,
                    "A charming bouquet of pink tulips.",
                    "assets/images/tulip.jpg"
                ),
                (
                    "Sunflower Bouquet",
                    "Sunflowers",
                    300.00,
                    12,
                    "A bright and cheerful sunflower bouquet.",
                    "assets/images/sunflower.jpg"
                ),
                (
                    "Baby's Breath",
                    "Baby's Breath",
                    250.00,
                    15,
                    "A delicate and elegant flower arrangement.",
                    "assets/images/baby_breath.jpg"
                )
            ]

            for product in products:

                name, category, price, stock, description, image = product

                # Find an existing product in this category.
                cursor.execute("""
                    SELECT product_id
                    FROM products
                    WHERE LOWER(TRIM(category)) = LOWER(TRIM(?))
                    ORDER BY product_id ASC
                    LIMIT 1
                """, (category,))

                existing = cursor.fetchone()

                if existing:

                    # Restore the original product details.
                    # Keep the existing ID and stock.
                    cursor.execute("""
                        UPDATE products
                        SET name = ?,
                            category = ?,
                            price = ?,
                            description = ?,
                            image = ?
                        WHERE product_id = ?
                    """, (
                        name,
                        category,
                        price,
                        description,
                        image,
                        existing["product_id"]
                    ))

                else:

                    # Insert the product if its category does not exist.
                    cursor.execute("""
                        INSERT INTO products
                        (name, category, price, stock, description, image)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, product)

            connection.commit()

            print("Original Bloom & Bliss products restored! 🌸")

        except Exception as error:

            connection.rollback()
            print("Product seeding error:", error)

        finally:
            connection.close()

    # ==========================================
    # GET ALL PRODUCTS
    # ==========================================

    @staticmethod
    def get_all():

        connection = get_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor()

            # Show only one product per original category.
            # This prevents old duplicate products from appearing.
            cursor.execute("""
                SELECT p.product_id,
                       p.name,
                       p.category,
                       p.price,
                       p.stock,
                       p.description,
                       p.image
                FROM products p
                INNER JOIN (
                    SELECT
                        LOWER(TRIM(category)) AS product_category,
                        MIN(product_id) AS keep_id
                    FROM products
                    WHERE LOWER(TRIM(category)) IN (
                        'roses',
                        'tulips',
                        'sunflowers',
                        'baby''s breath'
                    )
                    GROUP BY LOWER(TRIM(category))
                ) AS selected
                ON p.product_id = selected.keep_id
                ORDER BY p.product_id
            """)

            return [dict(row) for row in cursor.fetchall()]

        except Exception as error:

            print("Unable to retrieve products:", error)
            return []

        finally:
            connection.close()

    # ==========================================
    # GET PRODUCT BY ID
    # ==========================================

    @staticmethod
    def get_by_id(product_id):

        connection = get_connection()

        if connection is None:
            return None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT product_id, name, category, price,
                       stock, description, image
                FROM products
                WHERE product_id = ?
            """, (product_id,))

            result = cursor.fetchone()

            return dict(result) if result else None

        except Exception as error:

            print("Unable to retrieve product:", error)
            return None

        finally:
            connection.close()

    # ==========================================
    # DELETE PRODUCT
    # ==========================================

    @staticmethod
    def delete_product(product_id):

        connection = get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            cursor.execute("""
                DELETE FROM products
                WHERE product_id = ?
            """, (product_id,))

            connection.commit()

            return cursor.rowcount > 0

        except Exception as error:

            connection.rollback()
            print("Delete product error:", error)
            return False

        finally:
            connection.close()
