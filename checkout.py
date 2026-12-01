
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QLineEdit, QTextEdit,
    QRadioButton, QButtonGroup, QMessageBox,
    QScrollArea
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt


PINK = "#E8A0A8"
DARK = "#513B3B"
CREAM = "#FFF9F6"
WHITE = "#FFFFFF"
LIGHT_PINK = "#FCE8E9"
GRAY = "#888888"


class CheckoutPage(QWidget):

    
    def __init__(
        self,
        parent=None,
        cart=None,
        customer=None,
        on_back=None,
        on_place_order=None,
    ):
        super().__init__(parent)

        # Store received data
        self.cart = cart if cart is not None else []
        self.customer = customer if customer is not None else {}

        self.on_back = on_back
        self.on_place_order = on_place_order

        self.setStyleSheet(f"background-color: {CREAM};")

        self.payment_method = "Cash on Delivery"

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)

        # Create checkout interface
        self.create_header()
        self.create_checkout_content()

        # Automatically fill in logged-in customer information
        self.name_entry.setText(
            self.customer.get("full_name", "")
        )
        self.email_entry.setText(
            self.customer.get("email", "")
        )
        self.phone_entry.setText(
            self.customer.get("phone", "")
        )

        # Customer details come from registration
        self.name_entry.setReadOnly(True)
        self.email_entry.setReadOnly(True)
        self.phone_entry.setReadOnly(True)

    # --------------------------------
    # HEADER
    # --------------------------------

    def create_header(self):

        header = QFrame()
        header.setFixedHeight(70)
        header.setStyleSheet(f"background-color: {WHITE};")

        layout = QHBoxLayout(header)
        layout.setContentsMargins(30, 0, 30, 0)

        title = QLabel("Bloom & Bliss  |  Checkout")
        title.setFont(QFont("Georgia", 22, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {DARK};")

        back_button = QPushButton("← Back to Cart")
        back_button.clicked.connect(self.go_back)
        back_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {LIGHT_PINK};
                color: {DARK};
                border: none;
                border-radius: 8px;
                padding: 10px 18px;
            }}
            QPushButton:hover {{
                background-color: #F5D5D8;
            }}
        """)

        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(back_button)

        self.main_layout.addWidget(header)

    # --------------------------------
    # CHECKOUT CONTENT
    # --------------------------------

    def create_checkout_content(self):

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(35, 25, 35, 25)

        heading = QLabel("Complete Your Order")
        heading.setFont(QFont("Georgia", 27, QFont.Weight.Bold))
        heading.setStyleSheet(f"color: {DARK};")

        layout.addWidget(heading)
        layout.addSpacing(15)

        columns = QHBoxLayout()
        columns.setSpacing(20)

        self.create_customer_form(columns)
        self.create_order_summary(columns)

        layout.addLayout(columns)

        scroll.setWidget(content)
        self.main_layout.addWidget(scroll)

    # --------------------------------
    # CUSTOMER FORM
    # --------------------------------

    def create_customer_form(self, parent_layout):

        form = QFrame()
        form.setStyleSheet(f"""
            QFrame {{
                background-color: {WHITE};
                border-radius: 15px;
            }}
        """)

        form.setMinimumWidth(350)

        layout = QVBoxLayout(form)
        layout.setContentsMargins(22, 20, 22, 22)
        layout.setSpacing(8)

        title = QLabel("Customer Information")
        title.setFont(QFont("Arial", 19, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {DARK};")

        layout.addWidget(title)
        layout.addSpacing(8)

        self.name_entry = self.create_input(layout, "Full Name")
        self.email_entry = self.create_input(layout, "Email Address")
        self.phone_entry = self.create_input(layout, "Phone Number")

        address_label = QLabel("Delivery Address")
        address_label.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        address_label.setStyleSheet(f"color: {DARK};")

        layout.addWidget(address_label)

        self.address_entry = QTextEdit()
        self.address_entry.setFixedHeight(85)
        self.address_entry.setPlaceholderText(
            "Enter your complete delivery address"
        )
        self.address_entry.setStyleSheet(f"""
            QTextEdit {{
                background-color: {CREAM};
                color: {DARK};
                border: 1px solid #E5D5D5;
                border-radius: 8px;
                padding: 7px;
            }}
        """)

        layout.addWidget(self.address_entry)
        layout.addSpacing(10)

        payment_title = QLabel("Payment Method")
        payment_title.setFont(QFont("Arial", 17, QFont.Weight.Bold))
        payment_title.setStyleSheet(f"color: {DARK};")

        layout.addWidget(payment_title)

        self.payment_group = QButtonGroup(self)

        payment_options = [
            "GCash (Simulated)",
            "Cash",
            "Cash on Delivery"
        ]

        for index, option in enumerate(payment_options):

            radio = QRadioButton(option)
            radio.setStyleSheet(f"""
                QRadioButton {{
                    color: {DARK};
                    font-size: 13px;
                    spacing: 8px;
                }}
                QRadioButton::indicator:checked {{
                    background-color: {PINK};
                    border: 2px solid {PINK};
                }}
            """)

            self.payment_group.addButton(radio, index)
            layout.addWidget(radio)

            if option == "Cash on Delivery":
                radio.setChecked(True)

        confirm_button = QPushButton("Confirm Order")
        confirm_button.setFixedHeight(45)
        confirm_button.clicked.connect(self.confirm_order)
        confirm_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {PINK};
                color: {WHITE};
                border: none;
                border-radius: 10px;
                font-size: 14px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #D98993;
            }}
        """)

        layout.addWidget(confirm_button)

        parent_layout.addWidget(form, 3)

    def create_input(self, parent_layout, placeholder):

        label = QLabel(placeholder)
        label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        label.setStyleSheet(f"color: {DARK};")

        parent_layout.addWidget(label)

        entry = QLineEdit()
        entry.setFixedHeight(38)
        entry.setPlaceholderText(
            f"Enter your {placeholder.lower()}"
        )
        entry.setStyleSheet(f"""
            QLineEdit {{
                background-color: {CREAM};
                color: {DARK};
                border: 1px solid #E5D5D5;
                border-radius: 8px;
                padding-left: 10px;
            }}
        """)

        parent_layout.addWidget(entry)

        return entry

    # --------------------------------
    # ORDER SUMMARY
    # --------------------------------

    def create_order_summary(self, parent_layout):

        summary = QFrame()
        summary.setMinimumWidth(260)
        summary.setMaximumWidth(380)
        summary.setStyleSheet(f"""
            QFrame {{
                background-color: {WHITE};
                border-radius: 15px;
            }}
        """)

        layout = QVBoxLayout(summary)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Order Summary")
        title.setFont(QFont("Arial", 19, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {DARK};")

        layout.addWidget(title)
        layout.addSpacing(10)

        for item in self.cart:

            name = item["name"]
            price = float(item["price"])
            quantity = int(item["quantity"])
            subtotal = price * quantity

            item_frame = QFrame()
            item_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: {CREAM};
                    border-radius: 8px;
                }}
            """)

            item_layout = QVBoxLayout(item_frame)
            item_layout.setContentsMargins(10, 8, 10, 8)

            item_name = QLabel(f"{name}  x{quantity}")
            item_name.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            item_name.setStyleSheet(f"color: {DARK};")

            item_price = QLabel(f"₱{subtotal:,.2f}")
            item_price.setStyleSheet(f"color: {GRAY};")

            item_layout.addWidget(item_name)
            item_layout.addWidget(item_price)

            layout.addWidget(item_frame)

        separator = QFrame()
        separator.setFixedHeight(2)
        separator.setStyleSheet(f"background-color: {LIGHT_PINK};")

        layout.addSpacing(10)
        layout.addWidget(separator)
        layout.addSpacing(10)

        total_label = QLabel("Total Amount")
        total_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        total_label.setStyleSheet(f"color: {DARK};")

        self.total_amount = QLabel(
            f"₱{self.calculate_total():,.2f}"
        )
        self.total_amount.setFont(QFont("Arial", 25, QFont.Weight.Bold))
        self.total_amount.setStyleSheet(f"color: {PINK};")

        layout.addWidget(total_label)
        layout.addWidget(self.total_amount)

        reminder = QLabel(
            "Please review your order before confirming."
        )
        reminder.setWordWrap(True)
        reminder.setStyleSheet(f"color: {GRAY}; font-size: 11px;")

        layout.addSpacing(8)
        layout.addWidget(reminder)
        layout.addStretch()

        parent_layout.addWidget(summary, 2)

    # --------------------------------
    # CALCULATIONS
    # --------------------------------

    def calculate_total(self):

        return sum(
            float(item["price"]) * int(item["quantity"])
            for item in self.cart
        )

    # --------------------------------
    # NAVIGATION
    # --------------------------------

    def go_back(self):

        if self.on_back:
            self.on_back()

    # --------------------------------
    # CONFIRM ORDER
    # --------------------------------

    def confirm_order(self):

        name = self.name_entry.text().strip()
        email = self.email_entry.text().strip()
        phone = self.phone_entry.text().strip()
        address = self.address_entry.toPlainText().strip()

        selected_button = self.payment_group.checkedButton()

        payment = (
            selected_button.text()
            if selected_button
            else "Cash on Delivery"
        )

        # REQUIRED FIELDS
        if not name or not email or not phone or not address:
            QMessageBox.warning(
                self,
                "Incomplete Information",
                "Please fill in all customer information."
            )
            return

        # EMAIL VALIDATION
        if "@" not in email or "." not in email:
            QMessageBox.warning(
                self,
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        # PHONE VALIDATION
        if not phone.isdigit() or len(phone) != 11:
            QMessageBox.warning(
                self,
                "Invalid Phone Number",
                "Please enter an 11-digit phone number."
            )
            return

        if not self.cart:
            QMessageBox.warning(
                self,
                "Empty Cart",
                "Your shopping cart is empty."
            )
            return

        customer_info = {
            "name": name,
            "email": email,
            "phone": phone,
            "address": address
        }

        total = self.calculate_total()

        if payment == "GCash (Simulated)":
            payment_note = (
                "\n\nPayment method: GCash (Simulated)."
            )
        elif payment == "Cash":
            payment_note = "\n\nPayment method: Cash."
        else:
            payment_note = "\n\nPayment method: Cash on Delivery."

        confirm = QMessageBox.question(
            self,
            "Order Confirmation",
            f"Customer: {name}\n"
            f"Payment: {payment}\n"
            f"Total: ₱{total:,.2f}\n\n"
            f"Would you like to place this order?"
            f"{payment_note}",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if confirm != QMessageBox.StandardButton.Yes:
            return

        order_items = []

        for item in self.cart:

            order_items.append({
                "product_id": item.get("id"),
                "name": item["name"],
                "price": float(item["price"]),
                "quantity": int(item["quantity"]),
                "subtotal": (
                    float(item["price"]) * int(item["quantity"])
                )
            })

        if self.on_place_order:

            self.on_place_order(
                customer_info,
                payment,
                order_items,
                total
            )


# ==========================================
# RECEIPT PAGE
# ==========================================

class ReceiptPage(QWidget):

    def __init__(self, parent=None, order=None, on_back_home=None):
        super().__init__(parent)

        self.order = order
        self.on_back_home = on_back_home

        self.setStyleSheet(f"background-color: {CREAM};")

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)

        self.create_receipt()

    def create_receipt(self):

        # HEADER
        header = QFrame()
        header.setFixedHeight(70)
        header.setStyleSheet(f"background-color: {WHITE};")

        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(30, 0, 30, 0)

        header_title = QLabel(
            "Bloom & Bliss  |  Order Receipt"
        )
        header_title.setFont(
            QFont("Georgia", 22, QFont.Weight.Bold)
        )
        header_title.setStyleSheet(f"color: {DARK};")

        header_layout.addWidget(header_title)

        self.main_layout.addWidget(header)

        # SCROLLABLE RECEIPT
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        receipt = QFrame()
        receipt.setMaximumWidth(700)
        receipt.setStyleSheet(f"""
            QFrame {{
                background-color: {WHITE};
                border-radius: 15px;
            }}
        """)

        layout = QVBoxLayout(receipt)
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(8)

        title = QLabel("Thank You for Your Order!")
        title.setFont(QFont("Georgia", 25, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {DARK};")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Your order has been confirmed.")
        subtitle.setStyleSheet(f"color: {GRAY};")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(15)

        customer = self.order["customer"]

        details = (
            f"Receipt No.: {self.order['transaction_id']}\n"
            f"Date: {self.order['date']}\n"
            f"Order Status: {self.order['status']}\n"
            f"Customer: {customer['name']}\n"
            f"Email: {customer['email']}\n"
            f"Phone: {customer['phone']}\n"
            f"Address: {customer['address']}\n"
            f"Payment Method: {self.order['payment_method']}"
        )

        details_label = QLabel(details)
        details_label.setWordWrap(True)
        details_label.setStyleSheet(
            f"color: {DARK}; font-size: 12px;"
        )

        layout.addWidget(details_label)
        layout.addSpacing(15)

        separator = QFrame()
        separator.setFixedHeight(2)
        separator.setStyleSheet(f"background-color: {LIGHT_PINK};")

        layout.addWidget(separator)
        layout.addSpacing(10)

        items_title = QLabel("Purchased Items")
        items_title.setFont(QFont("Arial", 17, QFont.Weight.Bold))
        items_title.setStyleSheet(f"color: {DARK};")

        layout.addWidget(items_title)

        for item in self.order["items"]:

            item_text = (
                f"{item['name']}  x{item['quantity']}     "
                f"₱{item['subtotal']:,.2f}"
            )

            item_label = QLabel(item_text)
            item_label.setStyleSheet(
                f"color: {DARK}; font-size: 12px;"
            )

            layout.addWidget(item_label)

        layout.addSpacing(10)
        layout.addWidget(separator)

        total_label = QLabel(
            f"TOTAL: ₱{self.order['total']:,.2f}"
        )
        total_label.setFont(QFont("Arial", 23, QFont.Weight.Bold))
        total_label.setStyleSheet(f"color: {PINK};")
        total_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        layout.addWidget(total_label)

        payment = self.order["payment_method"]

        if payment == "GCash (Simulated)":
            payment_message = "GCash payment: Simulated"
        elif payment == "Cash":
            payment_message = "Payment method: Cash"
        else:
            payment_message = "Payment method: Cash on Delivery"

        payment_label = QLabel(payment_message)
        payment_label.setStyleSheet(
            f"color: {GRAY}; font-size: 11px;"
        )
        payment_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        layout.addWidget(payment_label)
        layout.addSpacing(15)

        home_button = QPushButton("Return to Homepage")
        home_button.setFixedSize(220, 45)
        home_button.clicked.connect(self.return_home)
        home_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {PINK};
                color: {WHITE};
                border: none;
                border-radius: 9px;
                font-size: 14px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #D98993;
            }}
        """)

        layout.addWidget(
            home_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        scroll.setWidget(receipt)

        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(25, 20, 25, 20)
        outer_layout.addWidget(scroll)

        container = QWidget()
        container.setLayout(outer_layout)

        self.main_layout.addWidget(container)

    def return_home(self):

        if self.on_back_home:
            self.on_back_home()
