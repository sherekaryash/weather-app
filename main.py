# main.py
# Main PyQt6 Application with styled UI and error handling

import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)
from PyQt6.QtGui import QFont, QPixmap, QIcon
from PyQt6.QtCore import Qt
from weather import get_weather

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        # --- Window setup ---
        self.setWindowTitle("Weather Pro 🌤")
        self.setGeometry(200, 100, 400, 500)
        self.setWindowIcon(QIcon("assets/icon.png"))

        # --- Background ---
        self.setStyleSheet("background-color: #f0f4ff;")

        # --- Fonts ---
        font_title = QFont("Segoe UI", 20, QFont.Weight.Bold)
        font_text = QFont("Segoe UI", 12)

        # --- Logo ---
        logo = QLabel()
        pixmap = QPixmap("assets/logo.png")
        logo.setPixmap(pixmap.scaled(100, 100, Qt.AspectRatioMode.KeepAspectRatio))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # --- Title ---
        title = QLabel("Weather Pro")
        title.setFont(font_title)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #1e88e5; margin-bottom: 10px;")

        # --- Input field ---
        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText("Enter city name...")
        self.city_input.setFont(font_text)
        self.city_input.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                border: 2px solid #90caf9;
                border-radius: 10px;
                background: white;
            }
        """)

        # --- Button ---
        self.search_btn = QPushButton("Get Weather")
        self.search_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        self.search_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.search_btn.setStyleSheet("""
            QPushButton {
                background-color: #42a5f5;
                color: white;
                border-radius: 10px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #1e88e5;
            }
        """)
        self.search_btn.clicked.connect(self.show_weather)

        # --- Output label ---
        self.output = QLabel("")
        self.output.setFont(font_text)
        self.output.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.output.setWordWrap(True)
        self.output.setStyleSheet("color: #333; margin-top: 20px;")

        # --- Layout ---
        vbox = QVBoxLayout()
        vbox.addWidget(logo)
        vbox.addWidget(title)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.search_btn)
        vbox.addWidget(self.output)
        vbox.setAlignment(Qt.AlignmentFlag.AlignTop)
        vbox.setContentsMargins(30, 30, 30, 30)
        self.setLayout(vbox)

    def show_weather(self):
        city = self.city_input.text().strip()
        if not city:
            QMessageBox.warning(self, "Input Error", "Please enter a city name.")
            return

        data = get_weather(city)
        if not data:
            QMessageBox.critical(self, "Error", "Failed to fetch weather. Try again.")
            return

        try:
            name = data["name"]
            country = data["sys"]["country"]
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"].title()
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]

            self.output.setText(f"""
                <b>📍 {name}, {country}</b><br>
                🌡 Temperature: <b>{temp}°C</b><br>
                ☁ Condition: <b>{desc}</b><br>
                💧 Humidity: <b>{humidity}%</b><br>
                🌬 Wind Speed: <b>{wind} m/s</b>
            """)
        except KeyError:
            QMessageBox.critical(self, "Error", "Invalid data received.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("assets/icon.png"))

    window = WeatherApp()
    window.show()

    sys.exit(app.exec())
