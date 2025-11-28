# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets
import form_login as login
import form_insert_data_barang as insb
import form_edit_data_barang as edb
import form_delete_data_barang as dlb
import form_lihat_data_barang as vlb
import mysql.connector

class Ui_MainWindow(object):

    def openInsert(self):
        dialog = insb.Ui_Dialog()   # class baru
        dialog.exec_()              # jalankan sebagai popup


    def openEdit(self):
        dialog = edb.Ui_Dialog()
        dialog.exec_()


    def openDelete(self):
        dialog = dlb.Ui_Dialog()
        dialog.exec_()
        


    # 👉 FUNGSI YANG KURANG (TAMBAHKAN INI)
    def openView(self):
        dialog = vlb.Ui_Dialog()
        dialog.exec_()


    def logout(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = login.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close()

    def setupUi(self, MainWindow):
        self.MainWindow = MainWindow
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(580, 520)

        # DARK MODE PREMIUM
        MainWindow.setStyleSheet("""
            QWidget{
                background:#121214; 
                color:#e6e6e6; 
                font-family:Segoe UI;
            }
            QLabel#title{
                font-size:24pt; 
                font-weight:700; 
                color:#fff;
            }
            QPushButton{
                background:#1f1f23; 
                border:1px solid #2f2f33; 
                color:#e6e6e6; 
                border-radius:12px; 
                padding:12px; 
                font-weight:700;
            }
            QPushButton:hover{
                border:1px solid #00aaff; 
                background:#27272a;
            }
            QPushButton#dangerBtn{
                background:#ff4d4d; 
                color:#fff;
            }
            QPushButton#dangerBtn:hover{
                background:#d93636;
            }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)

        # TITLE
        self.title = QtWidgets.QLabel("DASHBOARD KASIR", self.centralwidget)
        self.title.setGeometry(0, 16, 580, 50)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        # BUTTONS
        self.btn_insert = QtWidgets.QPushButton("INSERT DATA BARANG", self.centralwidget)
        self.btn_insert.setGeometry(60, 110, 220, 140)
        self.btn_insert.clicked.connect(self.openInsert)

        self.btn_edit = QtWidgets.QPushButton("UPDATE DATA BARANG", self.centralwidget)
        self.btn_edit.setGeometry(300, 110, 220, 140)
        self.btn_edit.clicked.connect(self.openEdit)

        self.btn_delete = QtWidgets.QPushButton("DELETE DATA BARANG", self.centralwidget)
        self.btn_delete.setGeometry(60, 270, 220, 140)
        self.btn_delete.clicked.connect(self.openDelete)

        # 👉 FIX: tombol lihat data harus connect
        self.btn_view = QtWidgets.QPushButton("LIHAT DATA BARANG", self.centralwidget)
        self.btn_view.setGeometry(300, 270, 220, 140)
        self.btn_view.clicked.connect(self.openView)  # FIXED

        # LOGOUT
        self.btn_logout = QtWidgets.QPushButton("LOGOUT", self.centralwidget)
        self.btn_logout.setGeometry(230, 430, 120, 44)
        self.btn_logout.setObjectName("dangerBtn")
        self.btn_logout.clicked.connect(self.logout)

        MainWindow.setCentralWidget(self.centralwidget)
