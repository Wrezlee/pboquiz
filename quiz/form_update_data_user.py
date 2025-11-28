# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets
import mysql.connector

class Ui_Dialog(QtWidgets.QDialog):

    def __init__(self):
        super().__init__()
        self.setupUi()

    def goBack(self):
        self.close()

    def loadUser(self):
        username = self.txt_username.text()

        if username == "":
            self.lbl_status.setText("⚠ Masukkan username terlebih dahulu")
            self.lbl_status.setStyleSheet("color:#ff4444;")
            return

        try:
            db = mysql.connector.connect(
                host="localhost", user="root", password="", database="my_oop_database"
            )
            cur = db.cursor()
            cur.execute("SELECT nama, password, level FROM user WHERE username=%s", (username,))
            data = cur.fetchone()
            cur.close()
            db.close()

            if data:
                self.txt_nama.setText(data[0])
                self.txt_password.setText(data[1])
                self.cmb_level.setCurrentText(data[2])
                self.lbl_status.setText("✔ Data ditemukan")
                self.lbl_status.setStyleSheet("color:#00ff88;")
            else:
                self.lbl_status.setText("❌ Username tidak ditemukan")
                self.lbl_status.setStyleSheet("color:#ff4444;")

        except Exception as e:
            self.lbl_status.setText(f"Error: {e}")
            self.lbl_status.setStyleSheet("color:#ff4444;")

    def updateUser(self):
        nama = self.txt_nama.text()
        username = self.txt_username.text()
        password = self.txt_password.text()
        level = self.cmb_level.currentText()

        if username == "":
            self.lbl_status.setText("⚠ Username harus diisi")
            self.lbl_status.setStyleSheet("color:#ff4444;")
            return

        try:
            db = mysql.connector.connect(
                host="localhost", user="root", password="", database="my_oop_database"
            )
            cur = db.cursor()

            sql = "UPDATE user SET nama=%s, password=%s, level=%s WHERE username=%s"
            cur.execute(sql, (nama, password, level, username))
            db.commit()

            cur.close()
            db.close()

            self.lbl_status.setText("✔ Data user berhasil diperbarui")
            self.lbl_status.setStyleSheet("color:#00ff88;")

        except Exception as e:
            self.lbl_status.setText(f"Error: {e}")
            self.lbl_status.setStyleSheet("color:#ff4444;")

    def setupUi(self):
        self.setWindowTitle("Update User")
        self.resize(430, 450)
        self.setModal(True)

        # ⭐ DARK MODE PREMIUM
        self.setStyleSheet("""
            QDialog {
                background-color: #1a1a1d;
                color: #ffffff;
                font-family: Segoe UI;
            }
            QLabel {
                color: #ffffff;
                font-size: 11pt;
            }
            QLabel#title {
                font-size: 20pt;
                font-weight: 700;
            }
            QLineEdit, QComboBox {
                background-color: #2b2b2f;
                border: 1px solid #3c3c42;
                border-radius: 6px;
                padding: 8px;
                color: white;
            }
            QPushButton {
                border-radius: 8px;
                padding: 8px;
                font-weight: bold;
                font-size: 11pt;
            }
            QPushButton#saveBtn {
                background-color: #0078ff;
                color: white;
            }
            QPushButton#saveBtn:hover {
                background-color: #0066dd;
            }
            QPushButton#backBtn {
                background-color: #ff4d4d;
                color: white;
            }
            QPushButton#backBtn:hover {
                background-color: #d93636;
            }
        """)

        # TITLE
        self.title = QtWidgets.QLabel("UPDATE DATA USER", self)
        self.title.setGeometry(0, 20, 430, 40)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        y = 90

        # INPUT - USERNAME
        self.lbl_username = QtWidgets.QLabel("Username :", self)
        self.lbl_username.setGeometry(30, y, 150, 30)

        self.txt_username = QtWidgets.QLineEdit(self)
        self.txt_username.setGeometry(160, y, 220, 30)

        self.btn_cari = QtWidgets.QPushButton("CARI", self)
        self.btn_cari.setGeometry(160, y+40, 220, 35)
        self.btn_cari.setObjectName("saveBtn")
        self.btn_cari.clicked.connect(self.loadUser)

        # INPUT - NAMA
        self.lbl_nama = QtWidgets.QLabel("Nama :", self)
        self.lbl_nama.setGeometry(30, y+100, 150, 30)

        self.txt_nama = QtWidgets.QLineEdit(self)
        self.txt_nama.setGeometry(160, y+100, 220, 30)

        # INPUT - PASSWORD
        self.lbl_password = QtWidgets.QLabel("Password :", self)
        self.lbl_password.setGeometry(30, y+150, 150, 30)

        self.txt_password = QtWidgets.QLineEdit(self)
        self.txt_password.setGeometry(160, y+150, 220, 30)

        # INPUT - LEVEL
        self.lbl_level = QtWidgets.QLabel("Level :", self)
        self.lbl_level.setGeometry(30, y+200, 150, 30)

        self.cmb_level = QtWidgets.QComboBox(self)
        self.cmb_level.setGeometry(160, y+200, 220, 30)
        self.cmb_level.addItems(["Admin", "Kasir"])

        # BUTTON BACK
        self.btn_back = QtWidgets.QPushButton("KEMBALI", self)
        self.btn_back.setGeometry(50, y+260, 150, 45)
        self.btn_back.setObjectName("backBtn")
        self.btn_back.clicked.connect(self.goBack)

        # BUTTON UPDATE
        self.btn_update = QtWidgets.QPushButton("UPDATE", self)
        self.btn_update.setGeometry(230, y+260, 150, 45)
        self.btn_update.setObjectName("saveBtn")
        self.btn_update.clicked.connect(self.updateUser)

        # STATUS
        self.lbl_status = QtWidgets.QLabel("", self)
        self.lbl_status.setGeometry(20, 420, 400, 22)
