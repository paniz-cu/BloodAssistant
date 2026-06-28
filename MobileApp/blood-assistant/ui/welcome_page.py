from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QSpinBox,
    QRadioButton,
    QButtonGroup,
    QPushButton,
    QFrame,
    QHBoxLayout,
    QMessageBox
)

from PySide6.QtCore import Qt


class WelcomePage(QWidget):

    def __init__(self, app):

        super().__init__()

        self.app = app

        self.build_ui()

    # ---------------------------------

    def build_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignCenter)

        card = QFrame()
        card.setObjectName("card")
        card.setFixedWidth(420)

        card_layout = QVBoxLayout()
        card_layout.setSpacing(15)

        # عنوان
        title = QLabel("Smart Lab Assistant")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("دستیار هوشمند تحلیل آزمایش خون")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        # نام
        name_label = QLabel("نام")

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("نام خود را وارد کنید")
        self.name_input.returnPressed.connect(self.start_app)

        # سن
        age_label = QLabel("سن")

        self.age_input = QSpinBox()
        self.age_input.setRange(1, 120)
        self.age_input.setValue(25)

        # جنسیت
        gender_label = QLabel("جنسیت")

        gender_layout = QHBoxLayout()

        self.male_radio = QRadioButton("مرد")
        self.female_radio = QRadioButton("زن")

        self.male_radio.setChecked(True)

        self.gender_group = QButtonGroup(self)
        self.gender_group.addButton(self.male_radio)
        self.gender_group.addButton(self.female_radio)

        gender_layout.addWidget(self.male_radio)
        gender_layout.addWidget(self.female_radio)

        # دکمه شروع
        start_button = QPushButton("شروع تحلیل")
        start_button.clicked.connect(self.start_app)

        # Layout
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)

        card_layout.addSpacing(10)

        card_layout.addWidget(name_label)
        card_layout.addWidget(self.name_input)

        card_layout.addWidget(age_label)
        card_layout.addWidget(self.age_input)

        card_layout.addWidget(gender_label)
        card_layout.addLayout(gender_layout)

        card_layout.addSpacing(10)

        card_layout.addWidget(start_button)

        card.setLayout(card_layout)

        main_layout.addWidget(card)

        self.setLayout(main_layout)

    # ---------------------------------

    def start_app(self):

        name = self.name_input.text().strip()

        age = self.age_input.value()

        gender = "مرد" if self.male_radio.isChecked() else "زن"

        if len(name) < 2:

            QMessageBox.warning(
                self,
                "خطا",
                "لطفاً نام معتبر وارد کنید"
            )

            return

        self.app.user_data = {
            "name": name,
            "age": age,
            "gender": gender
        }

        self.app.go_to_dashboard()
