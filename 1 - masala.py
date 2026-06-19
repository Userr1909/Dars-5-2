# Berilgan vazifalarni PyQt5 da bajaring.
# Vazifalarni bajarishda yangi classlar hosil qilish talab qilinmaydi.

# 1-masala. Tugmacha bosilganda Labelga 1 va 100 orasidagi random sonni chiqaruvchi dastur yozing.
import os
import random
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton
from PyQt5.QtGui import QFont

font1 = QFont("Comic Sans MS", 30)
font2 = QFont("Gabriola", 30)

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Super App - Random")
oyna.setGeometry(1400, 200, 405, 720)
oyna.setStyleSheet("background-color: #8cd9fa;")

text1 = QLabel(oyna)
text1.setText("0")
text1.setFont(font1)
text1.setGeometry(25, 50, 355, 80)
text1.setStyleSheet("""
    color: red;
    font-weight: bold;
""")
text1.setProperty("alignment", 0x0004 | 0x0080)

btn1 = QPushButton(oyna)
btn1.setText("Random Son")
btn1.setGeometry(125, 300, 155, 50)
btn1.setStyleSheet("""
    font-size: 20px;
    font-weight: bold;
    background-color: #22c70c;
    border-radius: 25px;
    border: 2px solid black;
""")

def func():
    tasodifiy_son = random.randint(1, 100)
    text1.setText(str(tasodifiy_son))

btn1.clicked.connect(func)

oyna.show()
app.exec_()
# tayyor
