
from pathlib import Path

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QCheckBox, QFrame,
    QMessageBox, QDialog
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

from models.customer import Customer


# COLORS
PINK = "#E8A0A8"
DARK = "#513B3B"
CREAM = "#FFF9F6"
WHITE = "#FFFFFF"
LIGHT_PINK = "#FCE8E9"


class LoginPage(QWidget):

    def __init__(self, parent=None, email=""):
        super().__init__(parent)

        self.parent_window = parent
        self.email = email

        self.setStyleSheet(f"""
            QWidget {{
                background-color: {CREAM};
                color: {DARK};
                font-family: Arial;
            }}
        """)

        self.create_login()
        self.email_entry.setText(email)
        
    def create_login(self):

        # MAIN LAYOUT
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # TOP LEFT LOGO
        header = QWidget()
        header.setStyleSheet(f"background-color: {CREAM};")

        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(55, 15, 55, 5)

        logo = QLabel("🌸  Bloom & Bliss")
        logo.setStyleSheet(f"""
            font-family: Georgia;
            font-size: 22px;
            font-weight: bold;
            color: {DARK};
        """)

        header_layout.addWidget(logo)
        header_layout.addStretch()

        main_layout.addWidget(header)

        # MAIN CONTAINER
        container = QFrame()
        container.setStyleSheet(f"""
            QFrame {{
                background-color: {WHITE};
                border-radius: 20px;
            }}
        """)

        container_layout = QHBoxLayout(container)
        container_layout.setContentsMargins(10, 10, 10, 10)
        container_layout.setSpacing(20)

        # LEFT PANEL
        left_panel = QFrame()
        left_panel.setMinimumWidth(350)
        left_panel.setStyleSheet(f"""
            QFrame {{
                background-color: {LIGHT_PINK};
                border-radius: 20px;
            }}
        """)

        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(20, 20, 20, 20)
        left_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # BRAND NAME
        brand = QLabel("Bloom & Bliss")
        brand.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand.setStyleSheet(f"""
            font-family: Georgia;
            font-size: 30px;
            font-weight: bold;
            color: {DARK};
            background: transparent;
        """)

        left_layout.addWidget(brand)

        tagline = QLabel("Where every flower tells a story.")
        tagline.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tagline.setStyleSheet(f"""
            font-family: Georgia;
            font-size: 14px;
            font-style: italic;
            color: {DARK};
            background: transparent;
        """)

        left_layout.addWidget(tagline)
        left_layout.addSpacing(15)

        # BOUQUET IMAGE
        image_label = QLabel()
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_label.setStyleSheet("background: transparent;")

        image_path = (
            Path(__file__).resolve().parents[1]
            / "assets" / "images" / "bouquet.jpg"
        )

        if image_path.exists():
            bouquet = QPixmap(str(image_path))

            image_label.setPixmap(
                bouquet.scaled(
                    300, 260,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )
        else:
            image_label.setText(
                "Please add bouquet.jpg\ninside assets/images"
            )
            image_label.setStyleSheet(
                f"color: {DARK}; font-size: 13px;"
            )

        left_layout.addWidget(image_label)

        message = QLabel(
            "Make someone's day\nbloom with beautiful flowers."
        )
        message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        message.setStyleSheet(f"""
            font-size: 15px;
            color: {DARK};
            background: transparent;
        """)

        left_layout.addWidget(message)
        left_layout.addStretch()

        # RIGHT PANEL
        right_panel = QFrame()
        right_panel.setStyleSheet(f"""
            QFrame {{
                background-color: {WHITE};
                border-radius: 20px;
            }}
        """)

        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(35, 35, 35, 35)
        right_layout.setSpacing(10)

        # WELCOME MESSAGE
        welcome = QLabel("Welcome Back!")
        welcome.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome.setStyleSheet(f"""
            font-size: 30px;
            font-weight: bold;
            color: {DARK};
            background: transparent;
        """)

        right_layout.addSpacing(25)
        right_layout.addWidget(welcome)

        description = QLabel(
            "Log in to explore our beautiful flowers."
        )
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        description.setStyleSheet("""
            font-size: 13px;
            color: #888888;
            background: transparent;
        """)

        right_layout.addWidget(description)
        right_layout.addSpacing(20)

        # EMAIL
        email_label = QLabel("Email Address")
        email_label.setStyleSheet(
            f"font-size: 13px; font-weight: bold; color: {DARK};"
        )

        right_layout.addWidget(email_label)

        self.email_entry = QLineEdit()
        self.email_entry.setPlaceholderText("Enter your email")
        self.email_entry.setFixedHeight(45)
        self.email_entry.setStyleSheet(self.input_style())

        right_layout.addWidget(self.email_entry)

        # PASSWORD
        password_label = QLabel("Password")
        password_label.setStyleSheet(
            f"font-size: 13px; font-weight: bold; color: {DARK};"
        )

        right_layout.addWidget(password_label)

        self.password_entry = QLineEdit()
        self.password_entry.setPlaceholderText("Enter your password")
        self.password_entry.setEchoMode(
            QLineEdit.EchoMode.Password
        )
        self.password_entry.setFixedHeight(45)
        self.password_entry.setStyleSheet(self.input_style())

        right_layout.addWidget(self.password_entry)

        # REMEMBER ME AND FORGOT PASSWORD
        options = QHBoxLayout()

        self.remember = QCheckBox("Remember me")
        self.remember.setStyleSheet(f"""
            QCheckBox {{
                font-size: 12px;
                color: {DARK};
                background: transparent;
            }}
            QCheckBox::indicator:checked {{
                background-color: {PINK};
            }}
        """)

        options.addWidget(self.remember)
        options.addStretch()

        forgot = QPushButton("Forgot Password?")
        forgot.setCursor(Qt.CursorShape.PointingHandCursor)
        forgot.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                color: {PINK};
                border: none;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background: {LIGHT_PINK};
            }}
        """)
        forgot.clicked.connect(self.forgot_password)

        options.addWidget(forgot)

        right_layout.addLayout(options)

        # LOGIN BUTTON
        login_button = QPushButton("LOG IN")
        login_button.setFixedHeight(48)
        login_button.setCursor(Qt.CursorShape.PointingHandCursor)
        login_button.setStyleSheet(self.button_style())
        login_button.clicked.connect(self.login)

        right_layout.addSpacing(10)
        right_layout.addWidget(login_button)

        # REGISTER BUTTON
        register_button = QPushButton(
            "Don't have an account? Create Account"
        )
        register_button.setCursor(Qt.CursorShape.PointingHandCursor)
        register_button.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                color: {DARK};
                border: none;
                font-size: 12px;
                padding: 8px;
            }}
            QPushButton:hover {{
                background: {LIGHT_PINK};
            }}
        """)
        register_button.clicked.connect(self.open_register)

        right_layout.addWidget(register_button)
        right_layout.addStretch()

        # ADD BOTH PANELS
        container_layout.addWidget(left_panel, 1)
        container_layout.addWidget(right_panel, 1)

        main_layout.addWidget(container, 1)

    # INPUT FIELD STYLE
    def input_style(self):
        return f"""
            QLineEdit {{
                background-color: {WHITE};
                color: {DARK};
                border: 1px solid {PINK};
                border-radius: 10px;
                padding: 10px;
                font-size: 13px;
            }}
            QLineEdit:focus {{
                border: 2px solid {PINK};
            }}
        """

    # BUTTON STYLE
    def button_style(self):
        return f"""
            QPushButton {{
                background-color: {PINK};
                color: {WHITE};
                border: none;
                border-radius: 12px;
                font-size: 14px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #D88791;
            }}
        """

    # LOGIN FUNCTION
    def login(self):

        email = self.email_entry.text().strip()
        password = self.password_entry.text()

        # CHECK EMPTY FIELDS
        if not email or not password:
            QMessageBox.warning(
                self,
                "Incomplete Information",
                "Please enter your email and password."
            )
            return

        # AUTHENTICATE CUSTOMER USING SQLITE
        customer_data, message = Customer.login(email, password)

        if customer_data:

            # OPEN HOMEPAGE
            if self.parent_window is not None:
                self.parent_window.show_homepage(customer_data)

        else:
            QMessageBox.warning(
                self,
                "Login Failed",
                message
            )

    # FORGOT PASSWORD
    def forgot_password(self):

        message = QDialog(self)
        message.setWindowTitle("Forgot Password")
        message.setFixedSize(350, 200)
        message.setStyleSheet(
            f"background-color: {CREAM};"
        )

        layout = QVBoxLayout(message)

        heading = QLabel("Forgot Your Password?")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet(f"""
            font-size: 20px;
            font-weight: bold;
            color: {DARK};
        """)

        description = QLabel(
            "Password recovery will be available\n"
            "once we implement the recovery feature."
        )
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        description.setStyleSheet(
            f"font-size: 12px; color: {DARK};"
        )

        close_button = QPushButton("CLOSE")
        close_button.setStyleSheet(self.button_style())
        close_button.clicked.connect(message.accept)

        layout.addWidget(heading)
        layout.addWidget(description)
        layout.addWidget(close_button)

        message.exec()

    # OPEN REGISTER PAGE
    def open_register(self):

        from views.register import RegisterPage

        if self.parent_window is not None:
            self.parent_window.show_page(RegisterPage)
