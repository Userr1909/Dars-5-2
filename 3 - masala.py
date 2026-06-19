# 3-masala. 2 ta LineEdit orqali ikkita sonni oling. Oynaga to'rtta tugmacha qo'shing ("Qo'shish", "Ayirish", "Ko'paytirish", "Bo'lish"). 
# Shu tugmachalar bosilganda, kiritilgan ikkita son o'rtasida mos amalni bajarib javobini labelga chiqaruvchi dastur tuzib.
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton
from PyQt5.QtGui import QFont

font1 = QFont("Comic Sans MS", 24)
font2 = QFont("Gabriola", 18)

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Super App - Kalkulyator")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #8cd9fa;")

line1 = QLineEdit(oyna)
line1.setGeometry(25, 40, 355, 50)
line1.setPlaceholderText("1-sonni kiriting...")
line1.setFont(QFont("Arial", 16))
line1.setStyleSheet("""
    background-color: white;
    border: 2px solid black;
""")

line2 = QLineEdit(oyna)
line2.setGeometry(25, 110, 355, 50)
line2.setPlaceholderText("2-sonni kiriting...")
line2.setFont(QFont("Arial", 16))
line2.setStyleSheet("""
    background-color: white;
    border: 2px solid black;
""")

text1 = QLabel(oyna)
text1.setText("Javob: ")
text1.setFont(font1)
text1.setGeometry(25, 180, 355, 60)
text1.setStyleSheet("""
    color: red;
    font-weight: bold;
""")

def qoshish():
    try:
        son1 = float(line1.text())
        son2 = float(line2.text())
        text1.setText(f"Javob: {son1 + son2}")
    except ValueError:
        text1.setText("Xatolik: Son kiriting!")

def ayirish():
    try:
        son1 = float(line1.text())
        son2 = float(line2.text())
        text1.setText(f"Javob: {son1 - son2}")
    except ValueError:
        text1.setText("Xatolik: Son kiriting!")

def kopaytirish():
    try:
        son1 = float(line1.text())
        son2 = float(line2.text())
        text1.setText(f"Javob: {son1 * son2}")
    except ValueError:
        text1.setText("Xatolik: Son kiriting!")

def bolish():
    try:
        son1 = float(line1.text())
        son2 = float(line2.text())
        if son2 == 0:
            text1.setText("Xatolik: Nolga bo'lib bo'lmaydi!")
        else:
            text1.setText(f"Javob: {son1 / son2}")
    except ValueError:
        text1.setText("Xatolik: Son kiriting!")

btn_plus = QPushButton(oyna)
btn_plus.setText("Qo'shish")
btn_plus.setGeometry(25, 270, 160, 50)
btn_plus.setStyleSheet("font-size: 18px; font-weight: bold; background-color: #22c70c; border-radius: 20px; border: 2px solid black;")
btn_plus.clicked.connect(qoshish)

btn_minus = QPushButton(oyna)
btn_minus.setText("Ayirish")
btn_minus.setGeometry(220, 270, 160, 50)
btn_minus.setStyleSheet("font-size: 18px; font-weight: bold; background-color: #22c70c; border-radius: 20px; border: 2px solid black;")
btn_minus.clicked.connect(ayirish)

btn_mult = QPushButton(oyna)
btn_mult.setText("Ko'paytirish")
btn_mult.setGeometry(25, 340, 160, 50)
btn_mult.setStyleSheet("font-size: 18px; font-weight: bold; background-color: #22c70c; border-radius: 20px; border: 2px solid black;")
btn_mult.clicked.connect(kopaytirish)

btn_div = QPushButton(oyna)
btn_div.setText("Bo'lish")
btn_div.setGeometry(220, 340, 160, 50)
btn_div.setStyleSheet("font-size: 18px; font-weight: bold; background-color: #22c70c; border-radius: 20px; border: 2px solid black;")
btn_div.clicked.connect(bolish)

oyna.show()
app.exec_()
# tayyor
