# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets
import form_login as login

import form_insert_data_user as ins
import form_update_data_user as upd
import form_delete_data_user as dlt
import form_lihat_data_user as view

import mysql.connector

class Ui_MainWindow(object):

    # OPEN FORMS
    def openInsert(self):
        dialog = ins.Ui_Dialog()
        dialog.exec_()


    def openUpdate(self):
        dialog = upd.Ui_Dialog()
        dialog.exec_()


    def openDelete(self):
        dialog = dlt.Ui_Dialog()
        dialog.exec_()


    def openView(self):
        dialog = view.Ui_Dialog()
        dialog.exec_()


    # LOGOUT
    def logout(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = login.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close()


    def setupUi(self, MainWindow):
        self.MainWindow = MainWindow

        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(520, 580)

        # 🌙 DARK MODE PREMIUM — SUDAH DISESUAIKAN FONT-NYA
        MainWindow.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #f0f0f0;
                font-family: Segoe UI;
            }
            QLabel#title {
                font-size: 24pt; 
                font-weight: 700;
                color: white;
            }
            QPushButton {
                background-color: #1f1f23;
                border: 1px solid #2f2f33;
                border-radius: 12px;
                padding: 12px;
                color: #e6e6e6;
                font-weight: 700;
                font-size: 10pt;     /* 🔥 FONT DIKECILKAN SESUAI DASHBOARD KASIR */
            }
            QPushButton:hover {
                background-color: #27272a;
                border: 1px solid #00aaff;
            }
            QPushButton#dangerBtn {
                background-color: #ff4d4d;
                border: none;
                color: white;
            }
            QPushButton#dangerBtn:hover {
                background-color: #d93636;
            }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)

        # TITLE
        self.title = QtWidgets.QLabel("DASHBOARD ADMIN", self.centralwidget)
        self.title.setGeometry(0, 20, 520, 50)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        # MENU BUTTONS (disesuaikan ukuran sama kasir)
        self.card1 = QtWidgets.QPushButton("INSERT DATA USER", self.centralwidget)
        self.card1.setGeometry(60, 100, 180, 130)
        self.card1.clicked.connect(self.openInsert)

        self.card2 = QtWidgets.QPushButton("UPDATE DATA USER", self.centralwidget)
        self.card2.setGeometry(280, 100, 180, 130)
        self.card2.clicked.connect(self.openUpdate)

        self.card3 = QtWidgets.QPushButton("DELETE DATA USER", self.centralwidget)
        self.card3.setGeometry(60, 260, 180, 130)
        self.card3.clicked.connect(self.openDelete)

        self.card4 = QtWidgets.QPushButton("LIHAT DATA USER", self.centralwidget)
        self.card4.setGeometry(280, 260, 180, 130)
        self.card4.clicked.connect(self.openView)

        # LOGOUT BUTTON
        self.logoutBtn = QtWidgets.QPushButton("LOGOUT", self.centralwidget)
        self.logoutBtn.setGeometry(200, 430, 120, 45)
        self.logoutBtn.setObjectName("dangerBtn")
        self.logoutBtn.clicked.connect(self.logout)

        MainWindow.setCentralWidget(self.centralwidget)
