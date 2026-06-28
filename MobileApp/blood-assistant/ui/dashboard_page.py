from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFrame
)

from PySide6.QtCore import Qt


class DashboardPage(QWidget):

    def __init__(self, app):
        super().__init__()

        self.app = app
        self.build_ui()

    def build_ui(self):

        self.main_layout = QVBoxLayout()
        self.main_layout.setAlignment(Qt.AlignTop)
        self.main_layout.setSpacing(20)

    
        self.welcome_label = QLabel()
        self.welcome_label.setObjectName("title")
        self.welcome_label.setAlignment(Qt.AlignCenter)

        self.main_layout.addWidget(self.welcome_label)

       
        score_card = QFrame()
        score_card.setObjectName("card")

        score_layout = QVBoxLayout()

        score_title = QLabel("Health Score")
        score_title.setObjectName("subtitle")
        score_title.setAlignment(Qt.AlignCenter)

        self.score_value = QLabel("—")
        self.score_value.setAlignment(Qt.AlignCenter)
        self.score_value.setStyleSheet(
            "font-size:40px;font-weight:bold;color:#2F80ED;"
        )

        score_layout.addWidget(score_title)
        score_layout.addWidget(self.score_value)

        score_card.setLayout(score_layout)

        self.main_layout.addWidget(score_card)

        
        action_card = QFrame()
        action_card.setObjectName("card")

        action_layout = QVBoxLayout()
        action_layout.setSpacing(15)

        input_button = QPushButton("ثبت آزمایش جدید")
        input_button.clicked.connect(self.open_input)

        history_button = QPushButton("تاریخچه آزمایش‌ها")
        history_button.setObjectName("secondary")
        history_button.clicked.connect(self.open_history)

        action_layout.addWidget(input_button)
        action_layout.addWidget(history_button)

        action_card.setLayout(action_layout)

        self.main_layout.addWidget(action_card)

        self.setLayout(self.main_layout)

   

    def set_user(self, user_data):

        name = user_data.get("name", "کاربر")

        self.welcome_label.setText(f"سلام {name} 👋")

        
        self.update_health_score(100)

    

    def update_health_score(self, score):

        self.score_value.setText(str(score))

        if score >= 85:
            color = "#27AE60"   
        elif score >= 60:
            color = "#F2994A"  
        else:
            color = "#EB5757"   

        self.score_value.setStyleSheet(
            f"font-size:40px;font-weight:bold;color:{color};"
        )

   

    def open_input(self):
        self.app.go_to_input()

    def open_history(self):
        self.app.go_to_history()
