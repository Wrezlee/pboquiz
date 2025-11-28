# -*- coding: utf-8 -*-
import mysql.connector
from PyQt5 import QtCore, QtWidgets
import dashboard_admin as da
import dashboard_kasir as dk


class Ui_MainWindow(object):

    def openDashboardAdmin(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = da.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close()

    def openDashboardKasir(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = dk.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close()

    def login(self):
        username = self.input_username.text()
        password = self.input_password.text()

        # koneksi database
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="my_oop_database"
        )
        cur = db.cursor()
        cur.execute("SELECT level FROM user WHERE username=%s AND password=%s",
                    (username, password))
        data = cur.fetchone()

        cur.close()
        db.close()

        if data is None:
            self.status.setText("❌ Username atau password salah!")
            return

        level = data[0].lower()

        if level == "admin":
            self.openDashboardAdmin()
        else:
            self.openDashboardKasir()

    def setupUi(self, MainWindow):
        self.MainWindow = MainWindow
        MainWindow.resize(480, 380)
        MainWindow.setWindowTitle("Login")

        # DARK MODE PREMIUM
        MainWindow.setStyleSheet("""
            QWidget { background:#1c1c1f; color:#fff; font-family:Segoe UI; }
            QLineEdit {
                background:#26262a; padding:10px; border-radius:8px;
                border:1px solid #3a3a3d;
            }
            QLineEdit:focus { border:1px solid #00aaff; }
            QPushButton {
                background:#00aaff; border:none; padding:12px;
                border-radius:10px; font-weight:bold;
            }
            QPushButton:hover { background:#0088dd; }
            QLabel#title { font-size:22pt; font-weight:bold; }
        """)

        self.central = QtWidgets.QWidget(MainWindow)

        # Title
        self.title = QtWidgets.QLabel("LOGIN", self.central)
        self.title.setGeometry(0, 30, 480, 40)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        # Input username
        self.input_username = QtWidgets.QLineEdit(self.central)
        self.input_username.setGeometry(90, 110, 300, 40)
        self.input_username.setPlaceholderText("Username")

        # Input password
        self.input_password = QtWidgets.QLineEdit(self.central)
        self.input_password.setGeometry(90, 170, 300, 40)
        self.input_password.setPlaceholderText("Password")
        self.input_password.setEchoMode(QtWidgets.QLineEdit.Password)

        # Button login
        self.btn_login = QtWidgets.QPushButton("LOGIN", self.central)
        self.btn_login.setGeometry(150, 240, 180, 45)
        self.btn_login.clicked.connect(self.login)

        # Status error
        self.status = QtWidgets.QLabel("", self.central)
        self.status.setGeometry(0, 300, 480, 40)
        self.status.setAlignment(QtCore.Qt.AlignCenter)
        self.status.setStyleSheet("color:#ff4444; font-weight:bold;")

        MainWindow.setCentralWidget(self.central)


# ----------------- AGAR BISA DI-RUN LANGSUNG -----------------
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
