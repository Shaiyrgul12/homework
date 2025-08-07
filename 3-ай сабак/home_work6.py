

import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QComboBox
)


class StudentManager(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Управление студентами")
        self.setGeometry(100, 100, 600, 500)

        self.connect_db()
        self.init_ui()

    def connect_db(self):
        """Подключение к базе данных и создание таблицы"""
        self.conn = sqlite3.connect("students.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                grade TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def init_ui(self):
        """Создание интерфейса"""
        # Ввод данных
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Name")

        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Age")

        self.grade_input = QComboBox()
        self.grade_input.addItems(["A", "B", "C", "D", "F"])

        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("ID (для удаления/обновления)")

        self.filter_age_input = QLineEdit()
        self.filter_age_input.setPlaceholderText("Минимальный возраст")

        # Кнопки
        self.add_button = QPushButton("Добавить")
        self.show_button = QPushButton("Показать всех")
        self.delete_button = QPushButton("Удалить по ID")
        self.update_button = QPushButton("Обновить по ID")
        self.filter_button = QPushButton("Фильтр по возрасту")

        # Таблица
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Age", "Grade"])

        # Layout
        layout = QVBoxLayout()

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.name_input)
        input_layout.addWidget(self.age_input)
        input_layout.addWidget(self.grade_input)

        layout.addLayout(input_layout)
        layout.addWidget(self.id_input)
        layout.addWidget(self.filter_age_input)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.show_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.filter_button)

        layout.addLayout(button_layout)
        layout.addWidget(self.table)

        self.setLayout(layout)

        # Подключение кнопок к методам
        self.add_button.clicked.connect(self.add_student)
        self.show_button.clicked.connect(self.show_all_students)
        self.delete_button.clicked.connect(self.delete_student_by_id)
        self.update_button.clicked.connect(self.update_student_by_id)
        self.filter_button.clicked.connect(self.filter_students_by_age)

    def add_student(self):
        """Добавление нового студента"""
        name = self.name_input.text().strip()
        age_text = self.age_input.text().strip()
        grade = self.grade_input.currentText()

        if not name or not age_text:
            return

        try:
            age = int(age_text)
        except ValueError:
            return

        self.cursor.execute(
            "INSERT INTO students (name, age, grade) VALUES (?, ?, ?)",
            (name, age, grade)
        )
        self.conn.commit()
        self.clear_inputs()
        self.show_all_students()

    def show_all_students(self):
        """Вывод всех студентов"""
        self.cursor.execute("SELECT * FROM students")
        rows = self.cursor.fetchall()
        self.display_table(rows)

    def delete_student_by_id(self):
        """Удаление студента по ID"""
        id_text = self.id_input.text().strip()
        if not id_text:
            return
        try:
            student_id = int(id_text)
        except ValueError:
            return

        self.cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.conn.commit()
        self.clear_inputs()
        self.show_all_students()

    def update_student_by_id(self):
        """Обновление данных студента по ID"""
        id_text = self.id_input.text().strip()
        name = self.name_input.text().strip()
        age_text = self.age_input.text().strip()
        grade = self.grade_input.currentText()

        if not id_text or not name or not age_text:
            return

        try:
            student_id = int(id_text)
            age = int(age_text)
        except ValueError:
            return

        self.cursor.execute("""
            UPDATE students SET name = ?, age = ?, grade = ?
            WHERE id = ?
        """, (name, age, grade, student_id))
        self.conn.commit()
        self.clear_inputs()
        self.show_all_students()

    def filter_students_by_age(self):
        """Фильтрация студентов по возрасту"""
        age_text = self.filter_age_input.text().strip()
        if not age_text:
            return
        try:
            min_age = int(age_text)
        except ValueError:
            return

        self.cursor.execute("SELECT * FROM students WHERE age >= ?", (min_age,))
        rows = self.cursor.fetchall()
        self.display_table(rows)

    def display_table(self, rows):
        """Отображение данных в QTableWidget"""
        self.table.setRowCount(0)
        for row_num, row_data in enumerate(rows):
            self.table.insertRow(row_num)
            for col_num, col_data in enumerate(row_data):
                self.table.setItem(row_num, col_num, QTableWidgetItem(str(col_data)))

    def clear_inputs(self):
        """Очистка полей ввода"""
        self.name_input.clear()
        self.age_input.clear()
        self.id_input.clear()
        self.filter_age_input.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StudentManager()
    window.show()
    sys.exit(app.exec())
