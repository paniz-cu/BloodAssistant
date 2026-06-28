from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QListWidget,
    QListWidgetItem,
)

from PySide6.QtCore import Qt

from core.db_manager import get_reports


class HistoryPage(QWidget):
    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window

        self.setStyleSheet("""
            QWidget {
                background-color: #0f172a;
                color: white;
                font-size: 16px;
            }

            QPushButton {
                background-color: #2563eb;
                padding: 10px;
                border-radius: 10px;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }

            QListWidget {
                background-color: #1e293b;
                border-radius: 10px;
                padding: 10px;
            }
        """)

        layout = QVBoxLayout()

        title = QLabel("History")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            margin-bottom: 20px;
        """)

        self.history_list = QListWidget()

        self.back_button = QPushButton("Back")
        self.back_button.clicked.connect(
            self.main_window.go_home
        )

        layout.addWidget(title)
        layout.addWidget(self.history_list)
        layout.addWidget(self.back_button)

        self.setLayout(layout)

    def load_history(self):

        self.history_list.clear()

        try:

            reports = get_reports()

            if not reports:
                self.history_list.addItem(
                    "No reports saved yet."
                )
                return

            for report in reports:

                report_id = report[0]
                created_at = report[1]
                score = report[2]
                name = report[3] if report[3] else "User"

                text = f"{name} | Score: {score} | {created_at}"

                item = QListWidgetItem(text)

                # ذخیره report_id برای استفاده بعدی
                item.setData(Qt.UserRole, report_id)

                self.history_list.addItem(item)

        except Exception as e:

            self.history_list.addItem(
                f"Error loading history: {str(e)}"
            )
