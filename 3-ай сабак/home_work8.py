

import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QLabel, QPushButton, QTableWidget, QTableWidgetItem,
    QComboBox, QSpinBox, QMessageBox
)


class LibraryApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Личная библиотека")
        self.setGeometry(100, 100, 800, 500)

        self.connect_db()
        self.init_ui()
        self.load_books()

    def connect_db(self):
       
        self.conn = sqlite3.connect("books.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER,
                genre TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()

    def init_ui(self):
      
        main_layout = QVBoxLayout()

        
        form_layout = QHBoxLayout()

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Название")

        self.author_input = QLineEdit()
        self.author_input.setPlaceholderText("Автор")

        self.year_input = QSpinBox()
        self.year_input.setRange(0, 2100)
        self.year_input.setValue(2024)

        self.genre_input = QComboBox()
        self.genre_input.addItems(["Роман", "Фантастика", "Поэзия", "Детектив", "Научная", "Другое"])

        form_layout.addWidget(QLabel("Название:"))
        form_layout.addWidget(self.title_input)
        form_layout.addWidget(QLabel("Автор:"))
        form_layout.addWidget(self.author_input)
        form_layout.addWidget(QLabel("Год:"))
        form_layout.addWidget(self.year_input)
        form_layout.addWidget(QLabel("Жанр:"))
        form_layout.addWidget(self.genre_input)

     
        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Добавить")
        self.edit_button = QPushButton("Редактировать")
        self.delete_button = QPushButton("Удалить")

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Поиск по названию или автору")
        self.search_button = QPushButton("Поиск")

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addStretch()
        button_layout.addWidget(self.search_input)
        button_layout.addWidget(self.search_button)

     
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Название", "Автор", "Год", "Жанр"])
        self.table.setSelectionBehavior(self.table.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

     
        self.add_button.clicked.connect(self.add_book)
        self.edit_button.clicked.connect(self.edit_book)
        self.delete_button.clicked.connect(self.delete_book)
        self.search_button.clicked.connect(self.search_books)
        self.table.cellClicked.connect(self.load_selected_book)

     
        main_layout.addLayout(form_layout)
        main_layout.addLayout(button_layout)
        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

    def load_books(self, query=None, params=()):
      
        if query is None:
            query = "SELECT id, title, author, year, genre FROM books ORDER BY created_at DESC"

        self.cursor.execute(query, params)
        books = self.cursor.fetchall()

        self.table.setRowCount(0)
        for row_num, book in enumerate(books):
            self.table.insertRow(row_num)
            for col_num, value in enumerate(book):
                self.table.setItem(row_num, col_num, QTableWidgetItem(str(value)))

    def add_book(self):
       
        title = self.title_input.text().strip()
        author = self.author_input.te_
