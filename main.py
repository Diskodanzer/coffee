from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
from PyQt6 import uic
import sys
import sqlite3


class Coffee(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('coffee.ui', self)
        self.button.clicked.connect(self.info)
    
    def info(self):
        db = sqlite3.connect('coffee.sqlite')
        cur = db.cursor()
        data = cur.execute("SELECT title, description, degree, price, volume, type FROM menu").fetchall()
        rows = len(data)
        cols = len(data[0])
        self.table.setRowCount(rows)
        self.table.setColumnCount(cols)
        self.table.setHorizontalHeaderLabels(['Название', 'Описание', 'Степень обжарки', 'Цена', 'Объём', 'Зёрна/Молотый'])
        for i in range(rows):
            for j in range(cols):
                self.table.setItem(i, j, QTableWidgetItem(str(data[i][j])))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    mn = Coffee()
    mn.show()
    sys.exit(app.exec())