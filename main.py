
import sys
from datetime import datetime

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QStackedWidget,
    QMessageBox
)

from database.db_setup import create_tables
from models.order import Order

from views.login import LoginPage
from views.home import HomePage
from views.cart import CartPage
from views.checkout import CheckoutPage, ReceiptPage


class BloomBlissApp(QMainWindow):

    def __init__(self, parent=None, email=""):
        super().__init__()

        # Initialize database tables
        create_tables()

        self.setWindowTitle("Bloom & Bliss | Flower Shop")
        self.setGeometry(100, 100, 1100, 720)
        self.setMinimumSize(950, 650)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #FFF9F6;
            }
        """)

        # APPLICATION DATA
        self.cart = []
        self.current_customer = None

        # PAGE CONTAINER
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.current_page = None

        # START WITH LOGIN
        self.show_page(LoginPage)

    # ==========================================
    # PAGE NAVIGATION
    # ==========================================

    def show_page(self, page_class, **kwargs):

        if self.current_page is not None:
            self.stack.removeWidget(self.current_page)
            self.current_page.deleteLater()

        self.current_page = page_class(self, **kwargs)

        self.stack.addWidget(self.current_page)
        self.stack.setCurrentWidget(self.current_page)

    # ==========================================
    # HOMEPAGE
    # ==========================================

    def show_homepage(self, customer_data=None):

        if customer_data is not None:
            self.current_customer = customer_data

        self.show_page(
            HomePage,
            cart=self.cart,
            on_open_cart=self.show_cart
        )

    # ==========================================
    # CART
    # ==========================================

    def show_cart(self):

        self.show_page(
            CartPage,
            cart=self.cart,
            on_continue=self.show_homepage,
            on_checkout=self.show_checkout
        )

    # ==========================================
    # CHECKOUT
    # ==========================================

    def show_checkout(self):

        if not self.cart:
            QMessageBox.warning(
                self,
                "Empty Cart",
                "Please add products to your cart first."
            )
            self.show_cart()
            return

        if not self.current_customer:
            QMessageBox.warning(
                self,
                "Login Required",
                "Please log in before placing an order."
            )
            self.show_page(LoginPage)
            return

        self.show_page(
            CheckoutPage,
            cart=self.cart,
            customer=self.current_customer,
            on_back=self.show_cart,
            on_place_order=self.complete_order
        )

    # ==========================================
    # SQLITE ORDER TRANSACTION
    # ==========================================

    def complete_order(
        self,
        customer_info,
        payment,
        order_items,
        total
    ):

        if not self.current_customer:
            QMessageBox.warning(
                self,
                "Login Required",
                "Please log in before placing an order."
            )
            return

        customer_id = self.current_customer["customer_id"]

        try:

            # SAVE ORDER AND ORDER ITEMS TO SQLITE
            order_id = Order.create_order(
                customer_id=customer_id,
                address=customer_info["address"],
                payment_method=payment,
                items=order_items,
                total=total
            )

            # PREPARE RECEIPT
            order = {
                "transaction_id": f"BB-{order_id:08d}",
                "date": datetime.now().strftime(
                    "%B %d, %Y %I:%M %p"
                ),
                "customer": customer_info,
                "payment_method": payment,
                "items": order_items,
                "total": total,
                "status": "Confirmed"
            }

        except Exception as error:

            QMessageBox.critical(
                self,
                "Order Error",
                f"Unable to save your order.\n\n{error}"
            )
            return

        # CLEAR CART ONLY AFTER SUCCESSFUL SAVING
        self.cart.clear()

        # DISPLAY RECEIPT
        self.show_page(
            ReceiptPage,
            order=order,
            on_back_home=self.show_homepage
        )


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = BloomBlissApp()
    window.show()

    sys.exit(app.exec())
