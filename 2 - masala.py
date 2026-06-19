# 2-masala. 1ta label va 3ta Button yarating va 1-buttonni bosganda Ismingiz, 2-buttonni bosganda Familiyangiz va 
# 3-buttonni bosganda tug'ilgan sanangiz Labelda chiqarib beruvchi dastur yozing.
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton
from PyQt5.QtGui import QFont

font1 = QFont("Comic Sans MS", 24)
font2 = QFont("Gabriola", 20)

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Super App - Ma'lumotlar")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #8cd9fa;")

text1 = QLabel(oyna)
text1.setText("Ma'lumotnoma") 
text1.setFont(font1)
text1.setGeometry(25, 60, 355, 80)
text1.setStyleSheet("""
    color: red;
    font-weight: bold;
""")

btn1 = QPushButton(oyna)
btn1.setText("Ism")
btn1.setGeometry(125, 200, 155, 50)
btn1.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
    background-color: #22c70c;
    border-radius: 25px;
    border: 2px solid black;
""")

btn2 = QPushButton(oyna)
btn2.setText("Familiya")
btn2.setGeometry(125, 280, 155, 50)
btn2.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
    background-color: #22c70c;
    border-radius: 25px;
    border: 2px solid black;
""")

btn3 = QPushButton(oyna)
btn3.setText("Tug'ilgan sana")
btn3.setGeometry(125, 360, 155, 50)
btn3.setStyleSheet("""
    font-size: 18px;
    font-weight: bold;
    background-color: #22c70c;
    border-radius: 25px;
    border: 2px solid black;
""")

def korsat_ism():
    text1.setText("Alijon")

def korsat_familiya():
    text1.setText("Valiyev")

def korsat_sana():
    text1.setText("15.08.2005")

btn1.clicked.connect(korsat_ism)
btn2.clicked.connect(korsat_familiya)
btn3.clicked.connect(korsat_sana)

oyna.show()
app.exec_()
# tayyor
