# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtWidgets
import mysql.connector

class Ui_Dialog(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.setupUi()

    def goBack(self):
        self.close()

    def loadTable(self):
        try:
            db = mysql.connector.connect(host="localhost", user="root", password="", database="my_oop_database")
            cur = db.cursor()
            cur.execute("SELECT * FROM user")
            self.data_user = cur.fetchall()
            columns = [col[0] for col in cur.description]
            cur.close()
            db.close()
        except Exception as e:
            self.data_user = []
            columns = []
            self.lbl_status.setText(f"Error: {e}")
            return

        self.table.setColumnCount(len(columns))
        self.table.setHorizontalHeaderLabels(columns)
        self.showData(self.data_user)

    def showData(self, data):
        self.table.setRowCount(len(data))
        for r, row in enumerate(data):
            for c, val in enumerate(row):
                self.table.setItem(r, c, QtWidgets.QTableWidgetItem(str(val)))
        self.table.resizeColumnsToContents()
        self.lbl_status.setText(f"✔ Menampilkan {len(data)} user")
        self.lbl_status.setStyleSheet("color:#00ff88;")

    def filterData(self, text):
        keyword = text.lower().strip()
        if keyword == "":
            self.showData(self.data_user)
            return
        filtered = []
        for row in self.data_user:
            if any(keyword in str(col).lower() for col in row):
                filtered.append(row)
        self.showData(filtered)

    def setupUi(self):
        self.setWindowTitle("Lihat Data User")
        self.resize(760, 560)
        self.setModal(True)
        self.setStyleSheet("""
            QDialog, QWidget { background:#1a1a1d; color:#ffffff; font-family: Segoe UI; }
            QLabel#title { font-size:20pt; font-weight:700; color:#ffffff; }
            QLineEdit { background:#2b2b2f; border:1px solid #3c3c42; border-radius:6px; padding:8px; color:white; }
            QTableWidget { background:#1f1f22; color:white; border:1px solid #333; }
            QHeaderView::section { background:#2c2c31; color:white; font-weight:600; padding:6px; }
            QPushButton { border-radius:8px; padding:8px; font-weight:bold; }
            QPushButton#backBtn { background:#ff4d4d; color:white; }
            QPushButton#backBtn:hover { background:#d93636; }
            QPushButton#refreshBtn { background:#00aaff; color:white; }
            QPushButton#refreshBtn:hover { background:#0088dd; }
        """)
        self.title = QtWidgets.QLabel("DATA USER", self)
        self.title.setGeometry(0, 12, 760, 36)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        self.input_search = QtWidgets.QLineEdit(self)
        self.input_search.setGeometry(20, 64, 320, 36)
        self.input_search.setPlaceholderText("🔍 Cari user (username/nama/level)...")
        self.input_search.textChanged.connect(self.filterData)

        self.btn_refresh = QtWidgets.QPushButton("Refresh", self)
        self.btn_refresh.setGeometry(360, 64, 120, 36)
        self.btn_refresh.setObjectName("refreshBtn")
        self.btn_refresh.clicked.connect(self.loadTable)

        self.btn_back = QtWidgets.QPushButton("KEMBALI", self)
        self.btn_back.setGeometry(500, 64, 120, 36)
        self.btn_back.setObjectName("backBtn")
        self.btn_back.clicked.connect(self.goBack)

        self.table = QtWidgets.QTableWidget(self)
        self.table.setGeometry(20, 120, 720, 380)
        self.table.setAlternatingRowColors(False)   # 🔥 Tidak belang
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #1f1f22;
                color: white;
                gridline-color: #333;
                selection-background-color: #2a82da;
            }
            QTableWidget QTableCornerButton::section {
                background-color: #1f1f22;
            }
            QHeaderView::section {
                background:#2c2c31;
                color:white;
                font-weight:600;
                padding:6px;
            }
            QScrollBar:vertical {
                background: #2a2a2d;
                width: 12px;
            }
        """)


        self.lbl_status = QtWidgets.QLabel("", self)
        self.lbl_status.setGeometry(20, 510, 720, 28)

        self.loadTable()
