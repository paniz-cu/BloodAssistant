APP_STYLE = """

/* =========================
   GLOBAL
========================= */

QWidget{
    background-color:#f4f7fb;
    font-family:"Sahel";
    font-size:14px;
    color:#1e293b;
}

/* =========================
   CARD
========================= */

QFrame#card{
    background:white;
    border-radius:24px;
    border:1px solid #e7edf5;
    padding:20px;
}

/* =========================
   TITLES
========================= */

QLabel#title{
    font-size:28px;
    font-weight:700;
    color:#0f172a;
    margin-bottom: 18px;
}

QLabel#subtitle{
    font-size:14px;
    color:#64748b;
}

/* =========================
   INPUTS
========================= */

QLineEdit,
QSpinBox,
QDoubleSpinBox,
QComboBox{

    background:white;
    border:2px solid #e2e8f0;
    border-radius:14px;
    padding:12px 16px;
    min-height:20px;
    color:#0f172a;

}

QLineEdit:focus,
QSpinBox:focus,
QDoubleSpinBox:focus,
QComboBox:focus{

    border:2px solid #3b82f6;
    background:#ffffff;

}

/* =========================
   BUTTONS
========================= */

QPushButton{

    background-color:#2563eb;
    color:white;
    border:none;
    border-radius:14px;
    padding:14px 20px;
    font-size:14px;
    font-weight:700;
    min-height:20px;

}

QPushButton:hover{
    background-color:#1d4ed8;
}

QPushButton:pressed{
    background-color:#1e40af;
}

/* =========================
   SECONDARY BUTTON
========================= */

QPushButton#secondary{

    background:#eff6ff;
    color:#2563eb;
    border:1px solid #bfdbfe;

}

QPushButton#secondary:hover{

    background:#dbeafe;

}

/* =========================
   SUCCESS BUTTON
========================= */

QPushButton#success{

    background:#10b981;

}

QPushButton#success:hover{

    background:#059669;

}

/* =========================
   LISTS
========================= */

QListWidget{

    background:white;
    border:none;
    border-radius:18px;
    padding:12px;

}

QListWidget::item{

    border-radius:12px;
    padding:14px;
    margin:6px;

}

QListWidget::item:hover{

    background:#eff6ff;

}

QListWidget::item:selected{

    background:#dbeafe;
    color:#1e3a8a;

}

/* =========================
   SCROLLBAR
========================= */

QScrollBar:vertical{
    border:none;
    background:transparent;
    width:10px;
}

QScrollBar::handle:vertical{
    background:#cbd5e1;
    border-radius:5px;
}

QScrollBar::handle:vertical:hover{
    background:#94a3b8;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical{
    height:0px;
}

/* =========================
   TABLE
========================= */

QTableWidget{

    background:white;
    border-radius:18px;
    gridline-color:#e2e8f0;
    border:none;

}

QHeaderView::section{

    background:#eff6ff;
    color:#1e3a8a;
    padding:10px;
    border:none;
    font-weight:700;

}

"""
