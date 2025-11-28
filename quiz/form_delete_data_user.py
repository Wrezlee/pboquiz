# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets
import mysql.connector

class Ui_Dialog(QtWidgets.QDialog):  # Sesuai cara pemanggilan kamu
    def __init__(self):
        super().__init__()
        self.setupUi(self)

    def searchUser(self):
        username = self.txt_username.text()

        if username == "":
            self.lbl_status.setText("⚠ Masukkan Username terlebih dahulu")
            return

        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="my_oop_database"
            )
            cur = db.cursor()
            sql = "SELECT nama, level FROM user WHERE username=%s"
            cur.execute(sql, (username,))
            result = cur.fetchone()
            cur.close()
            db.close()

            if result:
                self.txt_nama.setText(result[0])
                self.txt_level.setText(result[1])

                self.btn_delete.setEnabled(True)
                self.lbl_status.setText("✔ Data user ditemukan")
            else:
                self.lbl_status.setText("❌ User tidak ditemukan")
                self.btn_delete.setEnabled(False)

        except Exception as e:
            self.lbl_status.setText(f"❌ Error: {str(e)}")

    def deleteUser(self):
        username = self.txt_username.text()

        if username == "":
            self.lbl_status.setText("⚠ Isi Username terlebih dahulu")
            return

        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="my_oop_database"
            )
            cur = db.cursor()
            sql = "DELETE FROM user WHERE username=%s"
            cur.execute(sql, (username,))
            db.commit()
            cur.close()
            db.close()

            self.lbl_status.setText("✔ User berhasil dihapus!")
            self.btn_delete.setEnabled(False)

            self.txt_username.clear()
            self.txt_nama.clear()
            self.txt_level.clear()

        except Exception as e:
            self.lbl_status.setText(f"❌ Error: {str(e)}")


    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(430, 410)

        # Dark mode premium
        Dialog.setStyleSheet("""
            QWidget {
                background-color: #1a1a1d;
                color: #e6e6e6;
                font-family: Segoe UI;
            }
            QLineEdit {
                background-color: #2c2c30;
                border: 1px solid #3d3d42;
                border-radius: 6px;
                padding: 6px;
            }
            QPushButton {
                background-color: #0078ff;
                padding: 8px;
                border-radius: 8px;
                font-weight: bold;
                color: white;
            }
            QPushButton:hover {
                background-color: #0066dd;
            }
            QPushButton#dangerBtn {
                background-color: #ff4d4d;
            }
            QPushButton#dangerBtn:hover {
                background-color: #d93636;
            }
            QLabel#title {
                font-size: 20pt;
                font-weight: bold;
            }
        """)

        # TITLE
        self.title = QtWidgets.QLabel("DELETE DATA USER", Dialog)
        self.title.setGeometry(0, 20, 430, 40)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        y = 90

        # USERNAME
        self.lbl_username = QtWidgets.QLabel("Username :", Dialog)
        self.lbl_username.setGeometry(30, y, 120, 30)

        self.txt_username = QtWidgets.QLineEdit(Dialog)
        self.txt_username.setGeometry(150, y, 180, 30)

        self.btn_search = QtWidgets.QPushButton("CARI", Dialog)
        self.btn_search.setGeometry(340, y, 60, 30)
        self.btn_search.clicked.connect(self.searchUser)

        # NAMA
        self.lbl_nama = QtWidgets.QLabel("Nama :", Dialog)
        self.lbl_nama.setGeometry(30, y+50, 120, 30)

        self.txt_nama = QtWidgets.QLineEdit(Dialog)
        self.txt_nama.setGeometry(150, y+50, 250, 30)
        self.txt_nama.setReadOnly(True)

        # LEVEL
        self.lbl_level = QtWidgets.QLabel("Level :", Dialog)
        self.lbl_level.setGeometry(30, y+90, 120, 30)

        self.txt_level = QtWidgets.QLineEdit(Dialog)
        self.txt_level.setGeometry(150, y+90, 250, 30)
        self.txt_level.setReadOnly(True)

        # DELETE BUTTON
        self.btn_delete = QtWidgets.QPushButton("HAPUS", Dialog)
        self.btn_delete.setGeometry(110, y+160, 100, 40)
        self.btn_delete.clicked.connect(self.deleteUser)
        self.btn_delete.setEnabled(False)

        # BACK BUTTON
        self.btn_back = QtWidgets.QPushButton("KEMBALI", Dialog)
        self.btn_back.setGeometry(230, y+160, 100, 40)
        self.btn_back.setObjectName("dangerBtn")
        self.btn_back.clicked.connect(Dialog.close)

        # STATUS
        self.lbl_status = QtWidgets.QLabel("", Dialog)
        self.lbl_status.setGeometry(20, 370, 390, 20)
        self.lbl_status.setStyleSheet("color: #00ff88; font-size: 10pt;")
