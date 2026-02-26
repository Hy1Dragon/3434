import sqlite3
from PyQt5.QtWidgets import QHBoxLayout, QVBoxLayout, QApplication, QWidget, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
from PyQt5.QtWidgets import QLineEdit, QListWidget
import random





def get_data():
    connection = sqlite3.connect('dela.db')# если такого файла нет то он будет создан
    cursor = connection.cursor()#к курсор будут применятся все методы связанные с бд
    cursor.execute('''CREATE TABLE IF NOT EXISTS lalit (name TXT,done INTEGER)''')#создает новую таблицу сас с полями name done если она не была создана ранее
    klon = cursor.execute("SELECT name,done FROM lalit")#получение данных из бд
#сас - где хранятся пары значений название дело и индекс
    print(cursor.fetchall())
    cursor.execute('''INSERT INTO lalit(name,done)VALUES(?,?)''',('1',0))
    cursor.execute('name')

    for paier in klon:#цикл для прохождение последовательности сас
        if paier[1] == 0:#если индекс заметки = 0(проверяем второй элемент из пары)
            listLeft.addItem(paier[0])#добавление заметки в левый список(добавляем первый элемент из пары то есть название дела)

        else:
            listRight.addItem(paier[0])

def delit_one(l):
    conection = sqlite3.connect('dela.db')
    l = listLeft.currentRow()
    lalit = conection.lalit
    lalit.currentItem().setText(l)
    conection.commit()
    conection.close()
def delit_two(l):
    conection = sqlite3.connect('dela.db')
    l = listLeft.currentRow()
    lalit = conection.lalit
    lalit.currentItem().setText(l)
    conection.commit()
    conection.close()





def add_el(a,b): #a, b - параметро
    conection = sqlite3.connect('dela.db')
    cursor = conection.cursor()
    cursor.execute("DELETE FROM lalit WHERE name= ? AND done = ?""",(a,b))#в скобках аргументы
    conection.commit()  # сохраннить изменения
    conection.close()

    get_data()
    conection.commit()#сохраннить изменения
    conection.close()
app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Underverse')

main_win.resize(1000,600)
main_win.show()
text1 = QLabel('Список дел:')
text2 = QLabel('Новое дело:')
text3 = QLabel('Сделано:')
button9 = QPushButton("переместить в спиосок дел")
button3 = QPushButton("переместить в сделано")
button_ydalit = QPushButton("удалить выбранную заметку")
button_dobavit = QPushButton("добавить")
listLeft = QListWidget()
listRight = QListWidget()
input_text = QLineEdit()
v_line = QVBoxLayout()
v2_line = QVBoxLayout()
main_line = QHBoxLayout()
h_line = QHBoxLayout()
h2_line = QHBoxLayout()
v3_line = QVBoxLayout()

v_line.addWidget(button3)
v_line.addWidget(button9)

v2_line.addWidget(text1)
v2_line.addWidget(listLeft)
v2_line.addWidget(text3)

v3_line.addWidget(text2)
v3_line.addWidget(listRight)



h2_line.addWidget(button_ydalit)
h2_line.addWidget(button_dobavit)

h_line.addWidget(listLeft)
h3_line.addWidget(listRight)





main_win.setLayout(v_line)
v2_line.addLayout(h2_line)



main_win.show()
app.exec_()

