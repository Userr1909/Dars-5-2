# 4-masala. Rang almashtiruvchi dastur
# Oynaga bitta Label va bitta Button joylashtiring. Button bosilganda Labelning matn rangi tasodifiy rangga o'zgaradigan dastur yozing.
# Misol ranglar: qizil, ko'k, yashil, sariq.
import os
import random
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton
from PyQt5.QtGui import QFont

font1 = QFont("Comic Sans MS", 26)

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Super App - Ranglar")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #8cd9fa;")

text1 = QLabel(oyna)
text1.setText("Salom Dunyo!")
text1.setFont(font1)
text1.setGeometry(25, 80, 355, 80)
text1.setStyleSheet("color: black; font-weight: bold;")

btn1 = QPushButton(oyna)
btn1.setText("Rangni o'zgartirish")
btn1.setGeometry(100, 280, 205, 50)
btn1.setStyleSheet("""
    font-size: 18px;
    font-weight: bold;
    background-color: #22c70c;
    border-radius: 25px;
    border: 2px solid black;
""")
ranglar = ["red", "blue", "green", "yellow", "purple", "orange", "white"]

def rang_almashtir():
    tasodifiy_rang = random.choice(ranglar)
    
    text1.setStyleSheet(f"color: {tasodifiy_rang}; font-weight: bold;")

btn1.clicked.connect(rang_almashtir)

oyna.show()
app.exec_()
# tayyor