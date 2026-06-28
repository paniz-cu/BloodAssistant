# ui/lab_input_page.py

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QComboBox,
    QDoubleSpinBox,
    QPushButton,
    QFrame,
    QFormLayout,
    QMessageBox,
)

from core.analyzer import analyze_lab_results



class LabInputPage(QWidget):

    def __init__(self, app):
        super().__init__()

        self.app = app
        self.input_fields = {}

        self.build_ui()


    def build_ui(self):

        main_layout = QVBoxLayout()

       
        title = QLabel("ثبت نتایج آزمایش")
        title.setObjectName("title")

        main_layout.addWidget(title)

        card = QFrame()
        card.setObjectName("card")

        form_layout = QFormLayout()

       
        self.test_type = QComboBox()

        self.test_type.addItems([
            "CBC (خون)",
            "Lipid (چربی)",
            "Kidney (کلیه)"
        ])

        self.test_type.currentIndexChanged.connect(
            self.update_fields
        )

        form_layout.addRow(
            "نوع آزمایش:",
            self.test_type
        )

        
        self.inputs_container = QFormLayout()

        form_layout.addRow(self.inputs_container)

        card.setLayout(form_layout)

        main_layout.addWidget(card)

       
        analyze_btn = QPushButton("تحلیل نتایج")

        analyze_btn.clicked.connect(
            self.analyze_lab
        )

        main_layout.addWidget(analyze_btn)

        self.setLayout(main_layout)

        
        self.update_fields()


    def update_fields(self):


        while self.inputs_container.rowCount():

            self.inputs_container.removeRow(0)

        current = self.test_type.currentText()

        fields = []

        
        if "CBC" in current:

            fields = [
                "WBC",
                "RBC",
                "Hemoglobin"
            ]

        
        elif "Lipid" in current:

            fields = [
                "Cholesterol",
                "Triglycerides",
                "HDL"
            ]

        
        else:

            fields = [
                "Creatinine",
                "Urea"
            ]

        self.input_fields = {}

       
        for field in fields:

            spin = QDoubleSpinBox()

            spin.setDecimals(2)
            spin.setRange(0, 10000)
            spin.setSingleStep(0.1)

            self.inputs_container.addRow(
                f"{field}:",
                spin
            )

            self.input_fields[field] = spin


    def analyze_lab(self):

        lab_data = {}

       
        for name, spin in self.input_fields.items():

            value = spin.value()

            if value > 0:

                lab_data[name] = value

     
        if not lab_data:

            QMessageBox.warning(
                self,
                "خطا",
                "لطفاً حداقل یک مقدار وارد کنید."
            )

            return

       
        gender = "مرد"

        if hasattr(self.app, "user_data"):

            gender = self.app.user_data.get(
                "gender",
                "مرد"
            )

        
        result = analyze_lab_results(
        lab_data,
        gender,
        name=name,
        age=0
    )


       
        self.app.show_result(result)


    def clear_inputs(self):

        self.test_type.setCurrentIndex(0)

        for spin in self.input_fields.values():

            spin.setValue(0)
