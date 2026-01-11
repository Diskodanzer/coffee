from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
from PyQt6 import uic
import sys
import sqlite3


class Coffee(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('addEditCoffeeForm.ui', self)
        self.button.clicked.connect(self.info)
        self.pushButton.clicked.connect(self.save)
        self.pushButton_2.clicked.connect(self.add)
    
    def info(self):
        db = sqlite3.connect('coffee.sqlite')
        cur = db.cursor()
        self.data = cur.execute("SELECT title, description, degree, price, volume, type FROM menu").fetchall()
        self.rows = len(self.data)
        self.cols = len(self.data[0])
        self.table.setRowCount(self.rows)
        self.table.setColumnCount(self.cols)
        self.table.setHorizontalHeaderLabels(['Название', 'Описание', 'Степень обжарки', 'Цена', 'Объём', 'Зёрна/Молотый'])
        for i in range(self.rows):
            for j in range(self.cols):
                self.table.setItem(i, j, QTableWidgetItem(str(self.data[i][j])))
    
    def save(self):
        db = sqlite3.connect('coffee.sqlite')
        cur = db.cursor()
        for i in range(self.rows):
            if i <= len(self.data) - 1:
                cur.execute("UPDATE menu SET title = ?, description = ?, degree = ?, price = ?, volume = ?, type = ? WHERE id = ?", (self.table.item(i, 0).text(), self.table.item(i, 1).text(), int(self.table.item(i, 2).text()), int(self.table.item(i, 3).text()), int(self.table.item(i, 4).text()), self.table.item(i, 5).text(), i + 1,)).fetchall()
                db.commit()
            else:
                cur.execute("INSERT INTO menu (title, description, degree, price, volume, type) VALUES (?, ?, ?, ?, ?, ?)", (self.table.item(i, 0).text(), self.table.item(i, 1).text(), int(self.table.item(i, 2).text()), int(self.table.item(i, 3).text()), int(self.table.item(i, 4).text()), self.table.item(i, 5).text(),)).fetchall()
                db.commit()
    def add(self):
        self.rows += 1
        self.table.setRowCount(self.rows)
        


if __name__ == '__main__':
    app = QApplication(sys.argv)
    mn = Coffee()
    mn.show()
    sys.exit(app.exec())