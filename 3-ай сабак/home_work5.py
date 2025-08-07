
import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QTextEdit
)


class StudentApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student DB App")
        self.setGeometry(100, 100, 400, 400)

       
        self.connect_db()

     
        self.init_ui()

    def init_ui(self):
      
        self.name_label = QLabel("Name:")
        self.name_input = QLineEdit()

        self.age_label = QLabel("Age:")
        self.age_input = QLineEdit()

        self.grade_label = QLabel("Grade:")
        self.grade_input = QLineEdit()

    
        self.add_button = QPushButton("Добавить")
        self.show_button = QPushButton("Показать всех")

        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)

   
        self.add_button.clicked.connect(self.add_student)
        self.show_button.clicked.connect(self.show_students)

        
        layout = QVBoxLayout()

       
        row1 = QHBoxLayout()
        row1.addWidget(self.name_label)
        row1.addWidget(self.name_input)

       
        row2 = QHBoxLayout()
        row2.addWidget(self.age_label)
        row2.addWidget(self.age_input)

        
        row3 = QHBoxLayout()
        row3.addWidget(self.grade_label)
        row3.addWidget(self.grade_input)

        
        row4 = QHBoxLayout()
        row4.addWidget(self.add_button)
        row4.addWidget(self.show_button)

      
        layout.addLayout(row1)
        layout.addLayout(row2)
        layout.addLayout(row3)
        layout.addLayout(row4)
        layout.addWidget(self.result_text)

        self.setLayout(layout)

    def connect_db(self):
        """Подключение к базе и создание таблицы (если нет)"""
        self.conn = sqlite3.connect("students.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            grade TEXT
        )
        """)
        self.conn.commit()

    def add_student(self):
        """Добавление записи в таблицу"""
        name = self.name_input.text().strip()
        age_text = self.age_input.text().strip()
        grade = self.grade_input.text().strip()

       
        if not name or not age_text or not grade:
            self.result_text.setText("Пожалуйста, заполните все поля.")
            return

        try:
            age = int(age_text)
        except ValueError:
            self.result_text.setText("Возраст должен быть числом.")
            return

        self.cursor.execute("""
        INSERT INTO students (name, age, grade)
        VALUES (?, ?, ?)
        """, (name, age, grade))
        self.conn.commit()

       
        self.name_input.clear()
        self.age_input.clear()
        self.grade_input.clear()

        self.result_text.setText("Студент добавлен!")

    def show_students(self):
        """Вывод всех студентов в QTextEdit"""
        self.cursor.execute("SELECT * FROM students")
        records = self.cursor.fetchall()

        if not records:
            self.result_text.setText("Записей пока нет.")
            return

        output = ""
        for row in records:
            student_id, name, age, grade = row
            output += f"ID: {student_id}, Name: {name}, Age: {age}, Grade: {grade}\n"

        self.result_text.setText(output)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StudentApp()
    window.show()
    sys.exit(app.exec())
