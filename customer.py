
import sqlite3
import hashlib
import secrets
import hmac

from database.db_connection import get_connection


class Customer:
    def __init__(self, full_name, email, phone, password):
        self.__full_name = full_name.strip()
        self.__email = email.strip().lower()
        self.__phone = phone.strip()
        self.__password = password

    # Secure password hashing
    @staticmethod
    def hash_password(password, salt=None):
        if salt is None:
            salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt),
            200000
        )

        return f"{salt}${password_hash.hex()}"

    # Verify entered password against stored hash
    @staticmethod
    def verify_password(password, stored_password):
        try:
            salt, saved_hash = stored_password.split("$")

            new_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                bytes.fromhex(salt),
                200000
            ).hex()

            return hmac.compare_digest(new_hash, saved_hash)

        except (ValueError, TypeError):
            return False

    # REGISTER CUSTOMER
    def register(self):
        if not all([
            self.__full_name,
            self.__email,
            self.__phone,
            self.__password
        ]):
            return False, "All fields are required."

        if "@" not in self.__email or "." not in self.__email:
            return False, "Please enter a valid email address."

        if len(self.__password) < 8:
            return False, "Password must contain at least 8 characters."

        connection = get_connection()

        if connection is None:
            return False, "Database connection failed."

        try:
            cursor = connection.cursor()

            secure_password = self.hash_password(self.__password)

            cursor.execute("""
                INSERT INTO customers
                (full_name, email, phone, password)
                VALUES (?, ?, ?, ?)
            """, (
                self.__full_name,
                self.__email,
                self.__phone,
                secure_password
            ))

            connection.commit()
            return True, "Account registered successfully!"

        except sqlite3.IntegrityError:
            connection.rollback()
            return False, "This email is already registered."

        except sqlite3.Error as error:
            connection.rollback()
            print("Registration error:", error)
            return False, "Unable to register account."

        finally:
            connection.close()

    # LOGIN CUSTOMER
    @staticmethod
    def login(email, password):
        connection = get_connection()

        if connection is None:
            return None, "Database connection failed."

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM customers
                WHERE email = ?
            """, (email.strip().lower(),))

            customer = cursor.fetchone()

            if customer is None:
                return None, "Invalid email or password."

            if not Customer.verify_password(
                password,
                customer["password"]
            ):
                return None, "Invalid email or password."

            # Do not return the password hash to the GUI
            customer_data = {
                "customer_id": customer["customer_id"],
                "full_name": customer["full_name"],
                "email": customer["email"],
                "phone": customer["phone"]
            }

            return customer_data, "Login successful!"

        except sqlite3.Error as error:
            print("Login error:", error)
            return None, "Unable to log in."

        finally:
            connection.close()
@staticmethod
def delete_customer(customer_id):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM customers WHERE customer_id = ?",
            (customer_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    except Exception as error:
        connection.rollback()
        print("Delete customer error:", error)
        return False

    finally:
        connection.close()