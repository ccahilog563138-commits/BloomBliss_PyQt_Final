
from pathlib import Path

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QLineEdit, QFrame,
    QScrollArea, QMessageBox
)
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt

from models.product import Product


# COLORS
PINK = "#E8A0A8"
DARK = "#513B3B"
CREAM = "#FFF9F6"
WHITE = "#FFFFFF"
LIGHT_PINK = "#FCE8E9"
GRAY = "#888888"


class HomePage(QWidget):

    def __init__(self, parent=None, cart=None, on_open_cart=None):
        super().__init__(parent)

        self.parent_window = parent
        self.cart = cart if cart is not None else []
        self.on_open_cart = on_open_cart

        Product.seed_defaults()
        self.products = self.load_products()

        self.selected_category = "All"
        self.image_refs = []

        self.setStyleSheet(f"background-color: {CREAM};")

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(10)

        self.create_header()
        self.create_banner()
        self.create_search()
        self.create_categories()
        self.create_product_section()

        self.display_products(self.products)
        self.update_cart_count()

    # --------------------------------
    # LOAD PRODUCTS
    # --------------------------------

    def load_products(self):

        database_products = Product.get_all()
        products = []

        for product in database_products:
            products.append({
                "id": product.get("product_id"),
                "name": product["name"],
                "category": product["category"],
                "price": float(product["price"]),
                "stock": int(product["stock"]),
                "description": product.get("description", ""),
                "image": product.get("image", "")
            })

        return products

    # --------------------------------
    # HEADER
    # --------------------------------

    def create_header(self):

        header = QFrame()
        header.setFixedHeight(75)
        header.setStyleSheet(f"background-color: {WHITE};")

        layout = QHBoxLayout(header)
        layout.setContentsMargins(35, 0, 35, 0)

        logo = QLabel("✿  Bloom & Bliss")
        logo.setFont(QFont("Georgia", 24, QFont.Weight.Bold))
        logo.setStyleSheet(f"color: {DARK};")

        self.cart_button = QPushButton("🛍  Cart (0)")
        self.cart_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.cart_button.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {DARK};
                font-size: 14px;
                font-weight: bold;
                border: none;
                padding: 10px;
            }}
            QPushButton:hover {{
                background-color: {LIGHT_PINK};
                border-radius: 8px;
            }}
        """)
        self.cart_button.clicked.connect(self.open_cart)

        layout.addWidget(logo)
        layout.addStretch()
        layout.addWidget(self.cart_button)

        self.main_layout.addWidget(header)

    # --------------------------------
    # WELCOME BANNER
    # --------------------------------

    def create_banner(self):

        banner = QFrame()
        banner.setFixedHeight(145)
        banner.setStyleSheet(f"""
            background-color: {LIGHT_PINK};
            border-radius: 15px;
        """)

        layout = QVBoxLayout(banner)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("Flowers for Every Moment 🌷")
        title.setFont(QFont("Georgia", 26, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {DARK};")

        subtitle = QLabel(
            "Find the perfect bouquet for someone special."
        )
        subtitle.setFont(QFont("Arial", 13))
        subtitle.setStyleSheet(f"color: {DARK};")

        layout.addWidget(title, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(subtitle, alignment=Qt.AlignmentFlag.AlignCenter)

        self.main_layout.addWidget(banner)

    # --------------------------------
    # SEARCH BAR
    # --------------------------------

    def create_search(self):

        self.search_entry = QLineEdit()
        self.search_entry.setPlaceholderText("Search for flowers...")
        self.search_entry.setFixedSize(1058, 40)

        self.search_entry.setStyleSheet(f"""
            QLineEdit {{
                background-color: {WHITE};
                color: {DARK};
                border: 1px solid {PINK};
                border-radius: 10px;
                padding-left: 12px;
                font-size: 13px;
            }}
        """)

        self.search_entry.textChanged.connect(self.search_products)

        self.main_layout.addWidget(self.search_entry)
        self.main_layout.addSpacing(12)

    # --------------------------------
    # CATEGORIES
    # --------------------------------

    def create_categories(self):

        category_frame = QWidget()
        layout = QHBoxLayout(category_frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        categories = [
            "All",
            "Roses",
            "Tulips",
            "Sunflowers",
            "Baby's Breath"
        ]

        self.category_buttons = {}
        
        layout.addStretch()  # 
        
        for category in categories:

            button = QPushButton(category)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setFixedHeight(35)

            button.clicked.connect(
                lambda checked=False, c=category:
                self.filter_category(c)
            )

            self.category_buttons[category] = button
            layout.addWidget(button)

        layout.addStretch()

        self.main_layout.addWidget(category_frame)
        self.main_layout.addSpacing(4)

        self.update_category_buttons()

    def update_category_buttons(self):

        for category, button in self.category_buttons.items():

            if category == self.selected_category:
                background = PINK
            else:
                background = WHITE

            button.setStyleSheet(f"""
                QPushButton {{
                    background-color: {background};
                    color: {DARK};
                    border: none;
                    border-radius: 17px;
                    padding: 5px 15px;
                    font-size: 12px;
                }}
                QPushButton:hover {{
                    background-color: #D88791;
                }}
            """)

    # --------------------------------
    # PRODUCT SECTION
    # --------------------------------

    def create_product_section(self):

        title = QLabel("Our Featured Flowers")
        title.setFont(QFont("Georgia", 21, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {DARK};")

        self.main_layout.addWidget(title)
        self.main_layout.addSpacing(8)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll_area.setStyleSheet(f"""
            QScrollArea {{
                background: transparent;
                border: none;
            }}
            QScrollBar:vertical {{
                background: {CREAM};
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }}
            QScrollBar::handle:vertical {{
                background: {PINK};
                min-height: 30px;
                border-radius: 5px;
            }}
            QScrollBar::handle:vertical:hover {{
                background: #D88791;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
                background: none;
            }}
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
                background: none;
            }}
        """)

        self.product_container = QWidget()
        self.product_layout = QGridLayout(self.product_container)
        self.product_layout.setContentsMargins(5, 5, 5, 15)
        self.product_layout.setHorizontalSpacing(18)
        self.product_layout.setVerticalSpacing(18)

        self.scroll_area.setWidget(self.product_container)

        self.main_layout.addWidget(self.scroll_area)

    # --------------------------------
    # DISPLAY PRODUCTS
    # --------------------------------

    def display_products(self, product_list):

        while self.product_layout.count():

            item = self.product_layout.takeAt(0)
            widget = item.widget()

            if widget:
                widget.deleteLater()

        self.image_refs.clear()

        if not product_list:

            empty_label = QLabel("No flowers found.")
            empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            empty_label.setStyleSheet(
                f"color: {GRAY}; font-size: 16px;"
            )

            self.product_layout.addWidget(empty_label, 0, 0)
            return

        for index, product in enumerate(product_list):

            row = index // 3
            column = index % 3

            card = QFrame()
            card.setMinimumWidth(200)
            card.setStyleSheet(f"""
                QFrame {{
                    background-color: {WHITE};
                    border: 1px solid {LIGHT_PINK};
                    border-radius: 15px;
                }}
            """)

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(15, 12, 15, 12)
            card_layout.setSpacing(5)

            # PRODUCT IMAGE
            image_label = QLabel()
            image_label.setFixedSize(180, 135)
            image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            image_path = product.get("image")

            if image_path:

                full_path = (
                    Path(__file__).resolve().parents[1] / image_path
                )

                pixmap = QPixmap(str(full_path))

                if not pixmap.isNull():
                    image_label.setPixmap(
                        pixmap.scaled(
                            180,
                            135,
                            Qt.AspectRatioMode.KeepAspectRatio,
                            Qt.TransformationMode.SmoothTransformation
                        )
                    )
                else:
                    image_label.setText("🌷")
                    image_label.setStyleSheet("font-size: 55px;")

            else:
                image_label.setText("🌷")
                image_label.setStyleSheet("font-size: 55px;")

            card_layout.addWidget(
                image_label,
                alignment=Qt.AlignmentFlag.AlignCenter
            )

            # PRODUCT NAME
            name_label = QLabel(product["name"])
            name_label.setFont(QFont("Arial", 15, QFont.Weight.Bold))
            name_label.setStyleSheet(f"color: {DARK};")
            name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            card_layout.addWidget(name_label)

            # CATEGORY
            category_label = QLabel(product["category"])
            category_label.setStyleSheet(
                f"color: {GRAY}; font-size: 12px;"
            )
            category_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            card_layout.addWidget(category_label)

            # PRICE
            price_label = QLabel(f"₱{product['price']:,.2f}")
            price_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
            price_label.setStyleSheet(f"color: {PINK};")
            price_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            card_layout.addWidget(price_label)

            # STOCK
            stock_label = QLabel(
                f"Available: {product['stock']}"
            )
            stock_label.setStyleSheet(
                f"color: {GRAY}; font-size: 11px;"
            )
            stock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            card_layout.addWidget(stock_label)

            # ADD TO CART
            add_button = QPushButton("Add to Cart")
            add_button.setFixedHeight(35)
            add_button.setCursor(Qt.CursorShape.PointingHandCursor)

            add_button.setStyleSheet(f"""
                QPushButton {{
                    background-color: {PINK};
                    color: {WHITE};
                    border: none;
                    border-radius: 8px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: #D88791;
                }}
                QPushButton:disabled {{
                    background-color: #CCCCCC;
                    color: #777777;
                }}
            """)

            add_button.setEnabled(product["stock"] > 0)
            add_button.clicked.connect(
                lambda checked=False, p=product: self.add_to_cart(p)
            )

            card_layout.addWidget(add_button)

            self.product_layout.addWidget(card, row, column)

        for column in range(3):
            self.product_layout.setColumnStretch(column, 1)

    # --------------------------------
    # SEARCH
    # --------------------------------

    def search_products(self, keyword):

        keyword = keyword.lower().strip()

        filtered = [
            product for product in self.products
            if keyword in product["name"].lower()
            or keyword in product["category"].lower()
        ]

        if self.selected_category != "All":
            filtered = [
                product for product in filtered
                if product["category"] == self.selected_category
            ]

        self.display_products(filtered)

    # --------------------------------
    # CATEGORY FILTER
    # --------------------------------

    def filter_category(self, category):

        self.selected_category = category
        self.update_category_buttons()

        self.search_products(self.search_entry.text())

    # --------------------------------
    # CART
    # --------------------------------

    def update_cart_count(self):

        total_items = sum(
            item["quantity"] for item in self.cart
        )

        self.cart_button.setText(f"🛍  Cart ({total_items})")

    def add_to_cart(self, product):

        existing_item = None

        for item in self.cart:
            if item["id"] == product["id"]:
                existing_item = item
                break

        if existing_item:

            if existing_item["quantity"] >= existing_item["stock"]:
                QMessageBox.warning(
                    self,
                    "Stock Limit",
                    "Sorry, you have reached the available stock."
                )
                return

            existing_item["quantity"] += 1

        else:

            new_item = product.copy()
            new_item["quantity"] = 1
            self.cart.append(new_item)

        self.update_cart_count()

        QMessageBox.information(
            self,
            "Bloom & Bliss",
            f"{product['name']} added to your cart!"
        )

    def open_cart(self):

        if self.on_open_cart:
            self.on_open_cart()
