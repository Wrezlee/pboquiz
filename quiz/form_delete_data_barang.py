# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets
import mysql.connector

class Ui_Dialog(QtWidgets.QDialog):  # ⬅ SESUAI CARA PEMANGGILAN KAMU
    def __init__(self):
        super().__init__()
        self.setupUi(self)

    def searchData(self):
        id_barang = self.txt_id.text()

        if id_barang == "":
            self.lbl_status.setText("⚠ Masukkan ID Barang terlebih dahulu")
            return

        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="my_oop_database"
            )
            cur = db.cursor()
            sql = "SELECT nama, stok, harga, kategori FROM barang WHERE id=%s"
            cur.execute(sql, (id_barang,))
            result = cur.fetchone()
            cur.close()
            db.close()

            if result:
                self.txt_nama.setText(result[0])
                self.txt_stok.setText(str(result[1]))
                self.txt_harga.setText(str(result[2]))
                self.txt_kategori.setText(result[3])

                self.btn_delete.setEnabled(True)
                self.lbl_status.setText("✔ Data ditemukan")
            else:
                self.lbl_status.setText("❌ Data tidak ditemukan")
                self.btn_delete.setEnabled(False)

        except Exception as e:
            self.lbl_status.setText(f"❌ Error: {str(e)}")


    def deleteData(self):
        id_barang = self.txt_id.text()

        if id_barang == "":
            self.lbl_status.setText("⚠ Isi ID Barang terlebih dahulu")
            return

        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="my_oop_database"
            )
            cur = db.cursor()
            sql = "DELETE FROM barang WHERE id=%s"
            cur.execute(sql, (id_barang,))
            db.commit()
            cur.close()
            db.close()

            self.lbl_status.setText("✔ Barang berhasil dihapus!")
            self.btn_delete.setEnabled(False)

            self.txt_nama.clear()
            self.txt_stok.clear()
            self.txt_harga.clear()
            self.txt_kategori.clear()

        except Exception as e:
            self.lbl_status.setText(f"❌ Error: {str(e)}")


    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(430, 430)

        # DARK MODE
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

        self.title = QtWidgets.QLabel("DELETE DATA BARANG", Dialog)
        self.title.setGeometry(0, 20, 430, 40)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        y = 90

        self.lbl_id = QtWidgets.QLabel("ID Barang:", Dialog)
        self.lbl_id.setGeometry(30, y, 120, 30)

        self.txt_id = QtWidgets.QLineEdit(Dialog)
        self.txt_id.setGeometry(150, y, 180, 30)

        self.btn_search = QtWidgets.QPushButton("CARI", Dialog)
        self.btn_search.setGeometry(340, y, 60, 30)
        self.btn_search.clicked.connect(self.searchData)

        self.lbl_nama = QtWidgets.QLabel("Nama :", Dialog)
        self.lbl_nama.setGeometry(30, y+50, 120, 30)

        self.txt_nama = QtWidgets.QLineEdit(Dialog)
        self.txt_nama.setGeometry(150, y+50, 250, 30)
        self.txt_nama.setReadOnly(True)

        self.lbl_stok = QtWidgets.QLabel("Stok :", Dialog)
        self.lbl_stok.setGeometry(30, y+90, 120, 30)

        self.txt_stok = QtWidgets.QLineEdit(Dialog)
        self.txt_stok.setGeometry(150, y+90, 250, 30)
        self.txt_stok.setReadOnly(True)

        self.lbl_harga = QtWidgets.QLabel("Harga :", Dialog)
        self.lbl_harga.setGeometry(30, y+130, 120, 30)

        self.txt_harga = QtWidgets.QLineEdit(Dialog)
        self.txt_harga.setGeometry(150, y+130, 250, 30)
        self.txt_harga.setReadOnly(True)

        self.lbl_kategori = QtWidgets.QLabel("Kategori :", Dialog)
        self.lbl_kategori.setGeometry(30, y+170, 120, 30)

        self.txt_kategori = QtWidgets.QLineEdit(Dialog)
        self.txt_kategori.setGeometry(150, y+170, 250, 30)
        self.txt_kategori.setReadOnly(True)

        self.btn_delete = QtWidgets.QPushButton("HAPUS", Dialog)
        self.btn_delete.setGeometry(110, y+230, 100, 40)
        self.btn_delete.clicked.connect(self.deleteData)
        self.btn_delete.setEnabled(False)

        self.btn_back = QtWidgets.QPushButton("KEMBALI", Dialog)
        self.btn_back.setGeometry(230, y+230, 100, 40)
        self.btn_back.setObjectName("dangerBtn")
        self.btn_back.clicked.connect(Dialog.close)

        self.lbl_status = QtWidgets.QLabel("", Dialog)
        self.lbl_status.setGeometry(20, 400, 400, 20)
        self.lbl_status.setStyleSheet("color: #00ff88; font-size: 10pt;")
