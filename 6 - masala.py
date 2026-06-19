# 6-masala. Hisoblagich
# Oynaga bir Label va ikkita Button joylashtiring: "+1" va "-1". Label dastlab 0 bo'ladi.
# +1 bosilganda qiymat oshadi, -1 bosilganda kamayadi.
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton
from PyQt5.QtGui import QFont

font1 = QFont("Comic Sans MS", 36)

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Super App - Hisoblagich")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #8cd9fa;")

hisob = 0

text1 = QLabel(oyna)
text1.setText(str(hisob))
text1.setFont(font1)
text1.setGeometry(25, 80, 355, 80)
text1.setStyleSheet("""
    color: red;
    font-weight: bold;
""")
text1.setProperty("alignment", 0x0004 | 0x0080)

def oshir():
    global hisob
    hisob += 1
    text1.setText(str(hisob))

def kamaytir():
    global hisob
    hisob -= 1
    text1.setText(str(hisob))

btn_plus = QPushButton(oyna)
btn_plus.setText("+1")
btn_plus.setGeometry(50, 240, 130, 60)
btn_plus.setStyleSheet("""
    font-size: 24px;
    font-weight: bold;
    background-color: #22c70c;
    border-radius: 20px;
    border: 2px solid black;
""")
btn_plus.clicked.connect(oshir)

btn_minus = QPushButton(oyna)
btn_minus.setText("-1")
btn_minus.setGeometry(225, 240, 130, 60)
btn_minus.setStyleSheet("""
    font-size: 24px;
    font-weight: bold;
    background-color: #cf3a0c;
    border-radius: 20px;
    border: 2px solid black;
""")
btn_minus.clicked.connect(kamaytir)

oyna.show()
app.exec_()
# tayyor