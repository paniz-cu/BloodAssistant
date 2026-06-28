# ui/result_page.py
from core.db_manager import save_report
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QTableWidget,
    QTableWidgetItem,
    QAbstractItemView,
    QHeaderView,
    QTextEdit,
    QSizePolicy,
    QMessageBox,

)



def _status_style(status: str) -> str:
    s = (status or "").lower()

    if s == "normal":
        return "color:#0F7B3E; font-weight:700;"

    if s in ("high", "low"):
        return "color:#B42318; font-weight:700;"

    return "color:#667085; font-weight:700;"


def _status_text_fa(status: str) -> str:

    s = (status or "").lower()

    mapping = {
        "normal": "نرمال",
        "high": "بالا",
        "low": "پایین",
        "unknown": "نامشخص"
    }

    return mapping.get(s, "نامشخص")


class ResultPage(QWidget):

    def __init__(self, app):
        super().__init__()

        self.app = app
        self._current = None

        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(14)

        # ================= HEADER =================

        header = QHBoxLayout()
        header.setSpacing(12)

        self.title = QLabel("نتیجه تحلیل آزمایش")
        self.title.setObjectName("pageTitle")

        header.addWidget(self.title, 1)

        self.btn_back = QPushButton("بازگشت به داشبورد")
        self.btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_back.clicked.connect(self._go_dashboard)

        header.addWidget(self.btn_back)

        self.btn_history = QPushButton("ذخیره در تاریخچه")
        self.btn_history.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_history.clicked.connect(self._save_to_history)

        header.addWidget(self.btn_history)

        root.addLayout(header)

        # ================= SUMMARY CARDS =================

        cards_row = QHBoxLayout()
        cards_row.setSpacing(14)

        self.card_score = self._make_card("Health Score", "--")
        self.card_abnormal = self._make_card("موارد غیر نرمال", "--")
        self.card_user = self._make_card("کاربر", "--")

        cards_row.addWidget(self.card_score)
        cards_row.addWidget(self.card_abnormal)
        cards_row.addWidget(self.card_user)

        root.addLayout(cards_row)

        # ================= MAIN CONTENT =================

        content = QHBoxLayout()
        content.setSpacing(14)

        # ---------- TABLE ----------

        self.table = QTableWidget(0, 6)

        self.table.setHorizontalHeaderLabels([
            "آزمایش",
            "مقدار",
            "واحد",
            "رنج نرمال",
            "وضعیت",
            "توضیح"
        ])

        self.table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.table.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )

        self.table.verticalHeader().setVisible(False)

        self.table.horizontalHeader().setStretchLastSection(True)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Interactive
        )

        self.table.setAlternatingRowColors(True)

        self.table.itemSelectionChanged.connect(
            self._on_row_selected
        )

        self.table.setColumnWidth(0, 120)
        self.table.setColumnWidth(1, 90)
        self.table.setColumnWidth(2, 90)
        self.table.setColumnWidth(3, 160)
        self.table.setColumnWidth(4, 90)

        content.addWidget(self.table, 3)

        # ---------- DETAILS PANEL ----------

        right = QVBoxLayout()
        right.setSpacing(10)

        self.details_title = QLabel("جزئیات")
        self.details_title.setObjectName("sectionTitle")

        right.addWidget(self.details_title)

        self.details_box = QTextEdit()
        self.details_box.setReadOnly(True)

        self.details_box.setPlaceholderText(
            "یک ردیف از جدول را انتخاب کنید تا جزئیات نمایش داده شود."
        )

        self.details_box.setMinimumWidth(340)

        self.details_box.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        right.addWidget(self.details_box, 1)

        self.note = QLabel(
            "هشدار: این تحلیل جایگزین تشخیص پزشک نیست."
        )

        self.note.setStyleSheet("color:#667085;")
        self.note.setWordWrap(True)

        right.addWidget(self.note)

        content.addLayout(right, 1)

        root.addLayout(content, 1)

        # ================= FOOTER =================

        footer = QHBoxLayout()

        footer.addStretch(1)

        self.btn_new = QPushButton("ثبت آزمایش جدید")

        self.btn_new.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.btn_new.clicked.connect(
            self._go_input
        )

        footer.addWidget(self.btn_new)

        root.addLayout(footer)

    # =====================================================
    # CARD HELPERS
    # =====================================================

    def _make_card(self, title: str, value: str):

        card = QFrame()
        card.setObjectName("card")

        layout = QVBoxLayout(card)

        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(6)

        title_label = QLabel(title)
        title_label.setStyleSheet(
            "color:#667085; font-weight:600;"
        )

        value_label = QLabel(value)

        value_label.setStyleSheet("""
            font-size:22px;
            font-weight:800;
            color:#101828;
        """)

        layout.addWidget(title_label)
        layout.addWidget(value_label)

        card.title_label = title_label
        card.value_label = value_label

        return card

    def _set_card_value(
        self,
        card: QFrame,
        text: str,
        color: str = "#101828"
    ):

        card.value_label.setText(text)

        card.value_label.setStyleSheet(f"""
            font-size:22px;
            font-weight:800;
            color:{color};
        """)

    # =====================================================
    # MAIN RESULT RENDER
    # =====================================================

    def set_result(self, data: dict):

        self._current = data or {}

        items = self._current.get("items", [])

        # ---------- SCORE ----------

        score = self._current.get("health_score", "--")
        abnormal = self._current.get("abnormal_count", 0)

        try:

            score_value = float(score)

            if score_value >= 90:
                score_color = "#0F7B3E"

            elif score_value >= 75:
                score_color = "#B54708"

            else:
                score_color = "#B42318"

            score_text = f"{int(score_value)}/100"

        except:

            score_color = "#101828"
            score_text = str(score)

        self._set_card_value(
            self.card_score,
            score_text,
            score_color
        )

        self._set_card_value(
            self.card_abnormal,
            str(abnormal),
            "#B42318" if abnormal else "#0F7B3E"
        )

        # ---------- USER INFO ----------

        user = getattr(self.app, "user_data", {})

        name = user.get("name", "—")
        age = user.get("age", "—")
        gender = user.get("gender", "—")

        self._set_card_value(
            self.card_user,
            f"{name} | {age} | {gender}",
            "#175CD3"
        )

        # ---------- TABLE ----------

        self.table.setRowCount(0)

        for row_data in items:

            row = self.table.rowCount()

            self.table.insertRow(row)

            test = str(row_data.get("test", ""))

            value = row_data.get("value", "")

            unit = str(row_data.get("unit", ""))

            normal_low = row_data.get("normal_low", "")

            normal_high = row_data.get("normal_high", "")

            status = str(
                row_data.get("status", "unknown")
            )

            summary = str(
                row_data.get("summary", "")
            )

            normal_text = f"{normal_low} تا {normal_high}"

            status_fa = _status_text_fa(status)

            cells = [
                QTableWidgetItem(test),
                QTableWidgetItem(str(value)),
                QTableWidgetItem(unit),
                QTableWidgetItem(normal_text),
                QTableWidgetItem(status_fa),
                QTableWidgetItem(summary)
            ]

            for col, item in enumerate(cells):

                item.setFlags(
                    item.flags() &
                    ~Qt.ItemFlag.ItemIsEditable
                )

                self.table.setItem(row, col, item)

            # status color

            status_item = self.table.item(row, 4)

            s = status.lower()

            if s == "normal":
                status_item.setForeground(
                    Qt.GlobalColor.darkGreen
                )

            elif s in ("high", "low"):
                status_item.setForeground(
                    Qt.GlobalColor.darkRed
                )

            else:
                status_item.setForeground(
                    Qt.GlobalColor.gray
                )

            status_item.setTextAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

        # auto select first abnormal row

        target_row = -1

        for i, row_data in enumerate(items):

            status = (
                row_data.get("status", "")
                .lower()
            )

            if status in ("high", "low"):

                target_row = i
                break

        if target_row == -1 and items:
            target_row = 0

        if target_row != -1:

            self.table.selectRow(target_row)

            self._render_details(
                items[target_row]
            )

    # =====================================================
    # DETAILS PANEL
    # =====================================================

    def _on_row_selected(self):

        if not self._current:
            return

        items = self._current.get("items", [])

        row = self.table.currentRow()

        if row < 0 or row >= len(items):
            return

        self._render_details(items[row])

    def _render_details(self, item: dict):

        test = item.get("test", "—")
        value = item.get("value", "—")
        unit = item.get("unit", "")

        normal_low = item.get("normal_low", "—")
        normal_high = item.get("normal_high", "—")

        status = item.get("status", "unknown")

        summary = item.get("summary", "")

        tips = item.get("tips", "")

        html = f"""
        <h3>{test}</h3>

        <p>
        <b>مقدار:</b> {value} {unit}<br>
        <b>رنج نرمال:</b> {normal_low} تا {normal_high}<br>
        <b>وضعیت:</b>
        <span style="{_status_style(status)}">
            {_status_text_fa(status)}
        </span>
        </p>

        <p>
        <b>توضیح:</b> {summary}
        </p>

        <p>
        <b>توصیه:</b> {tips}
        </p>
        """

        self.details_box.setHtml(html)

    # =====================================================
    # NAVIGATION
    # =====================================================

    def _go_dashboard(self):

        if hasattr(self.app, "go_to_dashboard"):
            self.app.go_to_dashboard()

    def _go_input(self):

        if hasattr(self.app, "go_to_input"):
            self.app.go_to_input()

    # =====================================================
    # HISTORY
    # =====================================================

    def _save_to_history(self):

        if not hasattr(self, "_current"):
            QMessageBox.warning(
                self,
                "خطا",
                "هیچ نتیجه‌ای برای ذخیره وجود ندارد."
            )
            return

        try:
            save_report(self._current)

            QMessageBox.information(
                self,
                "موفق",
                "آزمایش در تاریخچه ذخیره شد."
            )

        except Exception as e:

            QMessageBox.critical(
                self,
                "خطا",
                f"ذخیره انجام نشد:\n{str(e)}"
            )

            print("SAVE ERROR:", e)

