from PyQt5 import QtCore, QtGui, QtWidgets
import mysql.connector

class Ui_Dialog(QtWidgets.QDialog):

    def __init__(self):
        super().__init__()
        self.setupUi()

    def goBack(self):
        self.close()

    def insertUser(self):
        nama = self.txt_nama.text()
        username = self.txt_username.text()
        password = self.txt_password.text()
        level = self.cmb_level.currentText()

        if username == "" or password == "":
            self.lbl_status.setText("⚠ Username & Password wajib diisi")
            self.lbl_status.setStyleSheet("color: #ff6666;")
            return

        try:
            db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="my_oop_database"
            )
            cur = db.cursor()
            sql = "INSERT INTO user (nama, username, password, level) VALUES (%s, %s, %s, %s)"
            cur.execute(sql, (nama, username, password, level))
            db.commit()
            cur.close()
            db.close()

            self.lbl_status.setText("✔ User berhasil ditambahkan!")
            self.lbl_status.setStyleSheet("color: #00ff88;")

            self.txt_nama.clear()
            self.txt_username.clear()
            self.txt_password.clear()

        except Exception as e:
            self.lbl_status.setText(f"❌ Error: {str(e)}")
            self.lbl_status.setStyleSheet("color: #ff6666;")


    def setupUi(self):
        self.setObjectName("Dialog")
        self.resize(420, 390)
        self.setModal(True)

        self.setStyleSheet("""
            QDialog {
                background-color: #1a1a1d;
                color: #ffffff;            /* ❤️ Semua teks default jadi putih */
                font-family: Segoe UI;
            }
            QLabel {
                color: #ffffff;            /* ❤️ Pastikan semua label putih */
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
            QLabel#title {
                font-size: 20pt;
                font-weight: 700;
                color: #ffffff;            /* ❤️ Title juga putih */
            }
        """)


        # TITLE
        self.title = QtWidgets.QLabel("INSERT DATA USER", self)
        self.title.setGeometry(0, 20, 420, 40)
        self.title.setAlignment(QtCore.Qt.AlignCenter)
        self.title.setObjectName("title")

        # LABELS
        y = 90
        self.lbl_nama = QtWidgets.QLabel("Nama :", self)
        self.lbl_nama.setGeometry(30, y, 120, 30)

        self.lbl_username = QtWidgets.QLabel("Username :", self)
        self.lbl_username.setGeometry(30, y+50, 120, 30)

        self.lbl_password = QtWidgets.QLabel("Password :", self)
        self.lbl_password.setGeometry(30, y+100, 120, 30)

        self.lbl_level = QtWidgets.QLabel("Level :", self)
        self.lbl_level.setGeometry(30, y+150, 120, 30)

        # INPUT FIELDS
        self.txt_nama = QtWidgets.QLineEdit(self)
        self.txt_nama.setGeometry(140, y, 230, 30)

        self.txt_username = QtWidgets.QLineEdit(self)
        self.txt_username.setGeometry(140, y+50, 230, 30)

        self.txt_password = QtWidgets.QLineEdit(self)
        self.txt_password.setGeometry(140, y+100, 230, 30)
        self.txt_password.setEchoMode(QtWidgets.QLineEdit.Password)

        self.cmb_level = QtWidgets.QComboBox(self)
        self.cmb_level.setGeometry(140, y+150, 230, 30)
        self.cmb_level.addItems(["Admin", "Kasir"])

        # BUTTON KEMBALI
        self.btn_back = QtWidgets.QPushButton("KEMBALI", self)
        self.btn_back.setGeometry(80, y+200, 120, 40)
        self.btn_back.setObjectName("backBtn")
        self.btn_back.clicked.connect(self.goBack)

        # BUTTON SIMPAN
        self.btn_insert = QtWidgets.QPushButton("SIMPAN", self)
        self.btn_insert.setGeometry(210, y+200, 120, 40)
        self.btn_insert.setObjectName("saveBtn")
        self.btn_insert.clicked.connect(self.insertUser)

        # STATUS LABEL
        self.lbl_status = QtWidgets.QLabel("", self)
        self.lbl_status.setGeometry(20, 350, 380, 22)
