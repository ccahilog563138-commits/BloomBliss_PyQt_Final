
from pathlib import Path

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QFrame, QMessageBox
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


class RegisterPage(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.parent_window = parent

        self.setStyleSheet(f"""
            QWidget {{
                background-color: {CREAM};
                color: {DARK};
                font-family: Arial;
            }}
        """)

        self.create_register()

    def create_register(self):

        # MAIN LAYOUT
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # TOP LOGO
        header = QWidget()
        header.setStyleSheet(f"background-color: {CREAM};")

        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(55, 12, 55, 5)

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

        brand = QLabel("Join Bloom & Bliss")
        brand.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand.setStyleSheet(f"""
            font-family: Georgia;
            font-size: 28px;
            font-weight: bold;
            color: {DARK};
            background: transparent;
        """)

        left_layout.addWidget(brand)

        tagline = QLabel(
            "Every beautiful moment starts with a flower."
        )
        tagline.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tagline.setWordWrap(True)
        tagline.setStyleSheet(f"""
            font-family: Georgia;
            font-size: 13px;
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
            image_label.setText("🌷  🌸  💐  🌹")
            image_label.setStyleSheet(
                "font-size: 45px; background: transparent;"
            )

        left_layout.addWidget(image_label)

        description = QLabel(
            "Create an account and discover\n"
            "beautiful flowers for every occasion."
        )
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        description.setStyleSheet(f"""
            font-size: 15px;
            color: {DARK};
            background: transparent;
        """)

        left_layout.addWidget(description)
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
        right_layout.setContentsMargins(35, 15, 35, 15)
        right_layout.setSpacing(5)

        # HEADING
        heading = QLabel("Create Account")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet(f"""
            font-size: 28px;
            font-weight: bold;
            color: {DARK};
            background: transparent;
        """)

        right_layout.addWidget(heading)

        subtitle = QLabel("Sign up to start shopping with us!")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            font-size: 12px;
            color: #888888;
            background: transparent;
        """)

        right_layout.addWidget(subtitle)
        right_layout.addSpacing(8)

        # INPUT FIELDS
        self.fullname_entry = self.create_field(
            right_layout, "Full Name", "Enter your full name"
        )

        self.email_entry = self.create_field(
            right_layout, "Email Address", "Enter your email"
        )

        self.phone_entry = self.create_field(
            right_layout, "Phone Number", "Enter your phone number"
        )

        self.password_entry = self.create_field(
            right_layout, "Password", "Create a password",
            password=True
        )

        self.confirm_entry = self.create_field(
            right_layout, "Confirm Password",
            "Re-enter your password", password=True
        )

        # CREATE ACCOUNT BUTTON
        register_button = QPushButton("CREATE ACCOUNT")
        register_button.setFixedHeight(43)
        register_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        register_button.setStyleSheet(self.button_style())
        register_button.clicked.connect(self.register)

        right_layout.addSpacing(8)
        right_layout.addWidget(register_button)

        # BACK TO LOGIN
        login_button = QPushButton(
            "Already have an account? Log In"
        )
        login_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        login_button.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                color: {DARK};
                border: none;
                font-size: 12px;
                padding: 8px;
            }}
            QPushButton:hover {{
                background-color: {LIGHT_PINK};
            }}
        """)

        login_button.clicked.connect(self.open_login)

        right_layout.addWidget(login_button)

        # ADD PANELS
        container_layout.addWidget(left_panel, 1)
        container_layout.addWidget(right_panel, 1)

        main_layout.addWidget(container, 1)

    # CREATE INPUT FIELD
    def create_field(self, parent, label, placeholder, password=False):

        field_label = QLabel(label)
        field_label.setStyleSheet(f"""
            font-size: 12px;
            font-weight: bold;
            color: {DARK};
            background: transparent;
        """)

        parent.addWidget(field_label)

        entry = QLineEdit()
        entry.setPlaceholderText(placeholder)
        entry.setFixedHeight(37)
        entry.setStyleSheet(f"""
            QLineEdit {{
                background-color: {WHITE};
                color: {DARK};
                border: 1px solid {PINK};
                border-radius: 9px;
                padding: 5px 10px;
                font-size: 12px;
            }}
            QLineEdit:focus {{
                border: 2px solid {PINK};
            }}
        """)

        if password:
            entry.setEchoMode(QLineEdit.EchoMode.Password)

        parent.addWidget(entry)

        return entry

    # BUTTON STYLE
    def button_style(self):
        return f"""
            QPushButton {{
                background-color: {PINK};
                color: {WHITE};
                border: none;
                border-radius: 10px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #D88791;
            }}
        """

    # REGISTER FUNCTION
    
    # REGISTER FUNCTION
    def register(self):

        fullname = self.fullname_entry.text().strip()
        email = self.email_entry.text().strip()
        phone = self.phone_entry.text().strip()
        password = self.password_entry.text()
        confirm = self.confirm_entry.text()

        if not all([fullname, email, phone, password, confirm]):
            QMessageBox.warning(
                self,
                "Incomplete Information",
                "Please fill in all fields."
            )
            return

        if "@" not in email or "." not in email:
            QMessageBox.warning(
                self,
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        if len(password) < 8:
            QMessageBox.warning(
                self,
                "Weak Password",
                "Password must contain at least 8 characters."
            )
            return

        if password != confirm:
            QMessageBox.critical(
                self,
                "Password Mismatch",
                "Your passwords do not match."
            )
            return

        customer = Customer(
            fullname,
            email,
            phone,
            password
        )

        success, message = customer.register()

        if success:
            QMessageBox.information(
                self,
                "Registration Successful",
                "Your account has been created successfully!"
            )

            if self.parent_window is not None:
                from views.login import LoginPage

                self.parent_window.show_page(
                    LoginPage,
                    email=email
                )

        else:
            QMessageBox.warning(
                self,
                "Registration Failed",
                message
            )

    # OPEN LOGIN PAGE
    def open_login(self):

        if self.parent_window is not None:
            from views.login import LoginPage

            self.parent_window.show_page(LoginPage)
