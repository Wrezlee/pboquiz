# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtWidgets
import mysql.connector

class Ui_Dialog(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.setupUi()

    def goBack(self):
        self.close()

    def insertBarang(self):
        kode = self.txt_id.text().strip()
        nama = self.txt_nama.text().strip()
        stok = self.spin_stok.value()
        harga = self.spin_harga.value()
        kategori = self.txt_kategori.text().strip()

        if kode == "" or nama == "":
            self.lbl_status.setText("⚠ ID & Nama wajib diisi")
            self.lbl_status.setStyleSheet("color:#ff4444;")
            return
        try:
            db = mysql.connector.connect(host="localhost", user="root", password="", database="my_oop_database")
            cur = db.cursor()
            cur.execute("INSERT INTO barang (id, nama, stok, harga, kategori) VALUES (%s,%s,%s,%s,%s)",
                        (kode, nama, stok, harga, kategori))
            db.commit()
            cur.close()
            db.close()
            self.lbl_status.setText("✔ Barang berhasil ditambahkan")
            self.lbl_status.setStyleSheet("color:#00ff88;")
            # clear
            self.txt_id.clear(); self.txt_nama.clear(); self.txt_kategori.clear()
            self.spin_stok.setValue(0); self.spin_harga.setValue(0)
        except Exception as e:
            self.lbl_status.setText(f"Error: {e}")
            self.lbl_status.setStyleSheet("color:#ff4444;")

    def setupUi(self):
        self.setWindowTitle("Insert Data Barang")
        self.resize(460, 420)
        self.setModal(True)
        self.setStyleSheet("""
            QDialog, QWidget { background:#1a1a1d; color:#ffffff; font-family: Segoe UI; }
            QLabel#title { font-size:20pt; font-weight:700; }
            QLabel { color:#ffffff; }
            QLineEdit, QSpinBox { background:#2b2b2f; border:1px solid #3c3c42; border-radius:6px; color:white; padding:6px; }
            QPushButton { border-radius:8px; padding:8px; font-weight:bold; }
            QPushButton#saveBtn { background:#0078ff; color:white; }
            QPushButton#backBtn { background:#ff4d4d; color:white; }
        """)
        self.title = QtWidgets.QLabel("INSERT DATA BARANG", self)
        self.title.setGeometry(0, 12, 460, 36)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        y = 70
        self.lbl_id = QtWidgets.QLabel("ID :", self); self.lbl_id.setGeometry(30, y, 120, 30)
        self.txt_id = QtWidgets.QLineEdit(self); self.txt_id.setGeometry(150, y, 270, 30); y += 45
        self.lbl_n = QtWidgets.QLabel("Nama :", self); self.lbl_n.setGeometry(30, y, 120, 30)
        self.txt_nama = QtWidgets.QLineEdit(self); self.txt_nama.setGeometry(150, y, 270, 30); y += 45
        self.lbl_stok = QtWidgets.QLabel("Stok :", self); self.lbl_stok.setGeometry(30, y, 120, 30)
        self.spin_stok = QtWidgets.QSpinBox(self); self.spin_stok.setGeometry(150, y, 120, 30); self.spin_stok.setMaximum(1000000); y += 45
        self.lbl_harga = QtWidgets.QLabel("Harga :", self); self.lbl_harga.setGeometry(30, y, 120, 30)
        self.spin_harga = QtWidgets.QSpinBox(self); self.spin_harga.setGeometry(150, y, 120, 30); self.spin_harga.setMaximum(1000000000); y += 45
        self.lbl_kategori = QtWidgets.QLabel("Kategori :", self); self.lbl_kategori.setGeometry(30, y, 120, 30)
        self.txt_kategori = QtWidgets.QLineEdit(self); self.txt_kategori.setGeometry(150, y, 270, 30)

        self.btn_back = QtWidgets.QPushButton("KEMBALI", self); self.btn_back.setGeometry(80, 350, 120, 40); self.btn_back.setObjectName("backBtn"); self.btn_back.clicked.connect(self.goBack)
        self.btn_save = QtWidgets.QPushButton("SIMPAN", self); self.btn_save.setGeometry(260, 350, 120, 40); self.btn_save.setObjectName("saveBtn"); self.btn_save.clicked.connect(self.insertBarang)

        self.lbl_status = QtWidgets.QLabel("", self); self.lbl_status.setGeometry(20, 390, 420, 20)
