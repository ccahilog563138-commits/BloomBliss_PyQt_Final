
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea, QMessageBox
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt


PINK = "#E8A0A8"
DARK = "#513B3B"
CREAM = "#FFF9F6"
WHITE = "#FFFFFF"
LIGHT_PINK = "#FCE8E9"
GRAY = "#888888"


class CartPage(QWidget):

    def __init__(
        self,
        parent=None,
        cart=None,
        on_continue=None,
        on_checkout=None
    ):
        super().__init__(parent)

        self.cart = cart if cart is not None else []
        self.on_continue = on_continue
        self.on_checkout = on_checkout

        self.setStyleSheet(f"background-color: {CREAM};")

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)

        self.create_header()
        self.create_cart_area()
        self.refresh_cart()

    # HEADER
    def create_header(self):

        header = QFrame()
        header.setFixedHeight(75)
        header.setStyleSheet(f"background-color: {WHITE};")

        layout = QHBoxLayout(header)
        layout.setContentsMargins(30, 0, 30, 0)

        logo = QLabel("✿ Bloom & Bliss")
        logo.setFont(QFont("Georgia", 23, QFont.Weight.Bold))
        logo.setStyleSheet(f"color: {DARK};")

        title = QLabel("MY SHOPPING CART")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {DARK};")

        layout.addWidget(logo)
        layout.addStretch()
        layout.addWidget(title)

        self.main_layout.addWidget(header)

    # CART CONTENT AREA
    def create_cart_area(self):

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        self.content = QWidget()
        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setContentsMargins(35, 20, 35, 20)
        self.content_layout.setSpacing(10)

        self.scroll_area.setWidget(self.content)
        self.main_layout.addWidget(self.scroll_area)

    # REFRESH CART
    def refresh_cart(self):

        while self.content_layout.count():

            item = self.content_layout.takeAt(0)
            widget = item.widget()

            if widget:
                widget.deleteLater()

        title = QLabel("Your Shopping Cart 🛍")
        title.setFont(QFont("Georgia", 24, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {DARK};")

        self.content_layout.addWidget(title)
        self.content_layout.addSpacing(10)

        if not self.cart:

            empty = QLabel("Your cart is empty.")
            empty.setAlignment(Qt.AlignmentFlag.AlignCenter)
            empty.setStyleSheet(
                f"color: {GRAY}; font-size: 17px; padding: 30px;"
            )

            self.content_layout.addWidget(empty)

        else:

            for item in self.cart:
                self.create_cart_item(item)

        self.create_summary()
        self.content_layout.addStretch()

    # ONE CART ITEM
    def create_cart_item(self, item):

        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {WHITE};
                border-radius: 12px;
            }}
        """)

        layout = QHBoxLayout(card)
        layout.setContentsMargins(20, 15, 20, 15)

        # PRODUCT DETAILS
        details = QVBoxLayout()

        name = QLabel(item["name"])
        name.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        name.setStyleSheet(f"color: {DARK};")

        price = QLabel(f"₱{float(item['price']):,.2f} each")
        price.setStyleSheet(f"color: {GRAY};")

        details.addWidget(name)
        details.addWidget(price)

        layout.addLayout(details)
        layout.addStretch()

        # QUANTITY CONTROLS
        controls = QHBoxLayout()

        minus = QPushButton("-")
        minus.setFixedSize(32, 32)
        minus.clicked.connect(
            lambda checked=False, p=item: self.change_quantity(p, -1)
        )

        quantity = QLabel(str(item["quantity"]))
        quantity.setFixedWidth(30)
        quantity.setAlignment(Qt.AlignmentFlag.AlignCenter)
        quantity.setStyleSheet(f"color: {DARK};")

        plus = QPushButton("+")
        plus.setFixedSize(32, 32)
        plus.clicked.connect(
            lambda checked=False, p=item: self.change_quantity(p, 1)
        )

        for button in (minus, plus):
            button.setStyleSheet(f"""
                QPushButton {{
                    background-color: {LIGHT_PINK};
                    color: {DARK};
                    border: none;
                    border-radius: 6px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: {PINK};
                }}
            """)

        controls.addWidget(minus)
        controls.addWidget(quantity)
        controls.addWidget(plus)

        layout.addLayout(controls)

        # REMOVE BUTTON
        remove = QPushButton("Remove")
        remove.setFixedSize(75, 32)
        remove.setStyleSheet("""
            QPushButton {
                background-color: #C96C76;
                color: white;
                border: none;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #AA505A;
            }
        """)
        remove.clicked.connect(
            lambda checked=False, p=item: self.remove_item(p)
        )

        layout.addWidget(remove)

        # SUBTOTAL
        subtotal = float(item["price"]) * int(item["quantity"])

        subtotal_label = QLabel(f"₱{subtotal:,.2f}")
        subtotal_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        subtotal_label.setStyleSheet(f"color: {PINK};")

        layout.addWidget(subtotal_label)

        self.content_layout.addWidget(card)

    # CHANGE QUANTITY
    def change_quantity(self, item, amount):

        new_quantity = int(item["quantity"]) + amount

        if new_quantity < 1:
            QMessageBox.warning(
                self,
                "Invalid Quantity",
                "Quantity cannot be less than 1."
            )
            return

        if new_quantity > int(item["stock"]):
            QMessageBox.warning(
                self,
                "Stock Limit",
                "Sorry, the available stock has been reached."
            )
            return

        item["quantity"] = new_quantity
        self.refresh_cart()

    # REMOVE PRODUCT
    def remove_item(self, item):

        confirm = QMessageBox.question(
            self,
            "Remove Product",
            f"Remove {item['name']} from your cart?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if confirm == QMessageBox.StandardButton.Yes:
            self.cart.remove(item)
            self.refresh_cart()

    # CALCULATE TOTAL
    def calculate_total(self):

        return sum(
            float(item["price"]) * int(item["quantity"])
            for item in self.cart
        )

    # ORDER SUMMARY
    def create_summary(self):

        summary = QFrame()
        summary.setStyleSheet(f"""
            QFrame {{
                background-color: {LIGHT_PINK};
                border-radius: 12px;
            }}
        """)

        layout = QVBoxLayout(summary)
        layout.setContentsMargins(20, 15, 20, 15)

        total = self.calculate_total()

        total_label = QLabel(
            f"Total Amount: ₱{total:,.2f}"
        )
        total_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        total_label.setStyleSheet(f"color: {DARK};")
        total_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(total_label)

        buttons = QHBoxLayout()
        buttons.setAlignment(Qt.AlignmentFlag.AlignCenter)

        continue_button = QPushButton("Continue Shopping")
        continue_button.clicked.connect(self.continue_shopping)
        continue_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {WHITE};
                color: {DARK};
                border: none;
                border-radius: 8px;
                padding: 12px 18px;
            }}
            QPushButton:hover {{
                background-color: #F5D6D9;
            }}
        """)

        checkout_button = QPushButton("Proceed to Checkout")
        checkout_button.setEnabled(bool(self.cart))
        checkout_button.clicked.connect(self.checkout)
        checkout_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {PINK};
                color: {WHITE};
                border: none;
                border-radius: 8px;
                padding: 12px 18px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #D88791;
            }}
            QPushButton:disabled {{
                background-color: #CCCCCC;
            }}
        """)

        buttons.addWidget(continue_button)
        buttons.addWidget(checkout_button)

        layout.addLayout(buttons)
        self.content_layout.addWidget(summary)

    # NAVIGATION
    def continue_shopping(self):

        if self.on_continue:
            self.on_continue()

    def checkout(self):

        if self.on_checkout:
            self.on_checkout()
