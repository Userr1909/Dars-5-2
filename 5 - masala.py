# 5-masala. Parol tekshiruvchi kichik ilova
# Oynaga bir LineEdit (parol kiritish uchun), bir Button va bir Label joylashtiring. Button bosilganda agar LineEditga "12345" yozilgan bo'lsa:
# Label -> "Parol to'g'ri" matnini ko'rsatadi.
# Aks holda:
# Label -> "Noto'g'ri parol" matnini ko'rsatadi.
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton
from PyQt5.QtGui import QFont

font1 = QFont("Comic Sans MS", 22)

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Parol Tekshirgich")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #8cd9fa;")

line_parol = QLineEdit(oyna)
line_parol.setGeometry(25, 60, 355, 50)
line_parol.setPlaceholderText("Parolni kiriting...")
line_parol.setEchoMode(QLineEdit.Password) 
line_parol.setFont(QFont("Arial", 16))
line_parol.setStyleSheet("""
    background-color: white;
    border: 2px solid black;
""")

text1 = QLabel(oyna)
text1.setText("Tizimga kirish")
text1.setFont(font1)
text1.setGeometry(25, 140, 355, 60)
text1.setStyleSheet("""
    color: black;
    font-weight: bold;
""")

def tekshir():
    kiritilgan_parol = line_parol.text()
    
    if kiritilgan_parol == "12345":
        text1.setText("Parol to'g'ri")
        text1.setStyleSheet("color: green; font-weight: bold;")
    else:
        text1.setText("Noto'g'ri parol")
        text1.setStyleSheet("color: red; font-weight: bold;")

btn1 = QPushButton(oyna)
btn1.setText("Tekshirish")
btn1.setGeometry(125, 240, 155, 50)
btn1.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
    background-color: #22c70c;
    border-radius: 25px;
    border: 2px solid black;
""")

btn1.clicked.connect(tekshir)

oyna.show()
app.exec_()
# tayyor
