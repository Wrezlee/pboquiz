# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtWidgets
import mysql.connector

class Ui_Dialog(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.setupUi()

    def goBack(self):
        self.close()

    def loadBarang(self):
        kode = self.txt_id.text().strip()
        if kode == "":
            self.lbl_status.setText("⚠ Masukkan ID barang")
            self.lbl_status.setStyleSheet("color:#ff4444;")
            return
        try:
            db = mysql.connector.connect(host="localhost", user="root", password="", database="my_oop_database")
            cur = db.cursor()
            cur.execute("SELECT nama, stok, harga, kategori FROM barang WHERE id=%s", (kode,))
            data = cur.fetchone()
            cur.close(); db.close()
            if not data:
                self.lbl_status.setText("❌ Barang tidak ditemukan")
                self.lbl_status.setStyleSheet("color:#ff4444;")
                return
            self.txt_nama.setText(str(data[0]))
            self.spin_stok.setValue(int(data[1]))
            self.spin_harga.setValue(int(data[2]))
            self.txt_kategori.setText(str(data[3]))
            self.lbl_status.setText("✔ Data dimuat")
            self.lbl_status.setStyleSheet("color:#00ff88;")
        except Exception as e:
            self.lbl_status.setText(f"Error: {e}")
            self.lbl_status.setStyleSheet("color:#ff4444;")

    def updateBarang(self):
        kode = self.txt_id.text().strip()
        nama = self.txt_nama.text().strip()
        stok = self.spin_stok.value()
        harga = self.spin_harga.value()
        kategori = self.txt_kategori.text().strip()
        if kode == "":
            self.lbl_status.setText("⚠ Masukkan ID barang")
            self.lbl_status.setStyleSheet("color:#ff4444;")
            return
        try:
            db = mysql.connector.connect(host="localhost", user="root", password="", database="my_oop_database")
            cur = db.cursor()
            cur.execute("UPDATE barang SET nama=%s, stok=%s, harga=%s, kategori=%s WHERE id=%s",
                        (nama, stok, harga, kategori, kode))
            db.commit()
            cur.close(); db.close()
            if cur.rowcount == 0:
                self.lbl_status.setText("❌ Barang tidak ditemukan")
                self.lbl_status.setStyleSheet("color:#ff4444;")
            else:
                self.lbl_status.setText("✔ Barang berhasil diperbarui")
                self.lbl_status.setStyleSheet("color:#00ff88;")
        except Exception as e:
            self.lbl_status.setText(f"Error: {e}")
            self.lbl_status.setStyleSheet("color:#ff4444;")

    def setupUi(self):
        self.setWindowTitle("Update Data Barang")
        self.resize(460, 460)
        self.setModal(True)
        self.setStyleSheet("""
            QDialog, QWidget { background:#1a1a1d; color:#ffffff; font-family: Segoe UI; }
            QLabel#title { font-size:20pt; font-weight:700; }
            QLabel { color:#ffffff; }
            QLineEdit, QSpinBox { background:#2b2b2f; border:1px solid #3c3c42; border-radius:6px; color:white; padding:6px; }
            QPushButton { border-radius:8px; padding:8px; font-weight:bold; }
            QPushButton#backBtn { background:#ff4d4d; color:white; }
            QPushButton#saveBtn { background:#0078ff; color:white; }
        """)
        self.title = QtWidgets.QLabel("UPDATE DATA BARANG", self)
        self.title.setGeometry(0, 12, 460, 36)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        y = 60
        self.lbl_id = QtWidgets.QLabel("ID :", self); self.lbl_id.setGeometry(30, y, 120, 30)
        self.txt_id = QtWidgets.QLineEdit(self); self.txt_id.setGeometry(150, y, 270, 30)
        self.btn_load = QtWidgets.QPushButton("MUAT", self); self.btn_load.setGeometry(150, y+40, 270, 34); self.btn_load.setObjectName("saveBtn"); self.btn_load.clicked.connect(self.loadBarang)

        y = 150
        self.lbl_n = QtWidgets.QLabel("Nama :", self); self.lbl_n.setGeometry(30, y, 120, 30)
        self.txt_nama = QtWidgets.QLineEdit(self); self.txt_nama.setGeometry(150, y, 270, 30)
        self.lbl_stok = QtWidgets.QLabel("Stok :", self); self.lbl_stok.setGeometry(30, y+50, 120, 30)
        self.spin_stok = QtWidgets.QSpinBox(self); self.spin_stok.setGeometry(150, y+50, 120, 30); self.spin_stok.setMaximum(1000000)
        self.lbl_harga = QtWidgets.QLabel("Harga :", self); self.lbl_harga.setGeometry(30, y+100, 120, 30)
        self.spin_harga = QtWidgets.QSpinBox(self); self.spin_harga.setGeometry(150, y+100, 150, 30); self.spin_harga.setMaximum(1000000000)
        self.lbl_kat = QtWidgets.QLabel("Kategori :", self); self.lbl_kat.setGeometry(30, y+150, 120, 30)
        self.txt_kategori = QtWidgets.QLineEdit(self); self.txt_kategori.setGeometry(150, y+150, 270, 30)

        self.btn_back = QtWidgets.QPushButton("KEMBALI", self); self.btn_back.setGeometry(60, 360, 140, 40); self.btn_back.setObjectName("backBtn"); self.btn_back.clicked.connect(self.goBack)
        self.btn_update = QtWidgets.QPushButton("UPDATE", self); self.btn_update.setGeometry(260, 360, 140, 40); self.btn_update.setObjectName("saveBtn"); self.btn_update.clicked.connect(self.updateBarang)

        self.lbl_status = QtWidgets.QLabel("", self); self.lbl_status.setGeometry(20, 410, 420, 20)
