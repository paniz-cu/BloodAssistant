import sys
from PySide6.QtWidgets import QApplication, QStackedWidget
from PySide6.QtCore import Qt
from core.db_manager import init_db


from ui.theme import APP_STYLE
from PySide6.QtGui import QFontDatabase



from ui.welcome_page import WelcomePage
from ui.dashboard_page import DashboardPage
from ui.lab_input_page import LabInputPage
from ui.result_page import ResultPage
from ui.history_page import HistoryPage



class SmartLabApp(QStackedWidget):

    def __init__(self):
        super().__init__()
        init_db()
        self.setWindowTitle("Smart Lab Assistant")
        self.setMinimumSize(1200, 700)
        self.setLayoutDirection(Qt.RightToLeft)

        # ذخیره اطلاعات کاربر
        self.user_data = {}

        # ایجاد صفحات
        self.welcome_page = WelcomePage(self)
        self.dashboard_page = DashboardPage(self)
        self.lab_input_page = LabInputPage(self)
        self.result_page = ResultPage(self)
        self.history_page = HistoryPage(self)

        # اضافه کردن صفحات به Stack
        self.addWidget(self.welcome_page)
        self.addWidget(self.dashboard_page)
        self.addWidget(self.lab_input_page)
        self.addWidget(self.result_page)
        self.addWidget(self.history_page)

        # صفحه شروع
        self.setCurrentWidget(self.welcome_page)

    # -------- Navigation --------

    def go_to_dashboard(self):
        self.dashboard_page.set_user(self.user_data)
        self.setCurrentWidget(self.dashboard_page)

    def go_to_input(self):
        self.lab_input_page.clear_inputs()
        self.setCurrentWidget(self.lab_input_page)

    def show_result(self, result):
        if result:
            self.result_page.set_result(result)
            self.setCurrentWidget(self.result_page)

    def go_to_history(self):
        self.history_page.load_history()
        self.setCurrentWidget(self.history_page)

    def go_home(self):
        self.setCurrentWidget(self.dashboard_page)


if __name__ == "__main__":

    app = QApplication(sys.argv)
    
    QFontDatabase.addApplicationFont("assets/fonts/Sahel.ttf")
    QFontDatabase.addApplicationFont("assets/fonts/Sahel-Bold.ttf")

    # اعمال تم کل برنامه
    app.setStyleSheet(APP_STYLE)

    window = SmartLabApp()
    window.show()

    sys.exit(app.exec())
