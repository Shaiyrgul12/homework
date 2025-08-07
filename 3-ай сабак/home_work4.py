

import sqlite3

# ---------- ЧАСТЬ 1: СОЗДАНИЕ БАЗЫ И ТАБЛИЦЫ ----------

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    email TEXT UNIQUE,
    grade INTEGER
)
""")

# ---------- ЧАСТЬ 2: ДОБАВЛЕНИЕ ДАННЫХ ----------

students_data = [
    ("John", 22, "john@example.com", 88),
    ("Emily", 19, "emily@example.com", 92),
    ("Michael", 24, "michael@example.com", 76),
    ("Sarah", 20, "sarah@example.com", 85),
    ("David", 21, "david@example.com", 90),
    ("Olivia", 18, "olivia@example.com", 95),
    ("James", 25, "james@example.com", 70),
    ("Sophia", 23, "sophia@example.com", 99),
    ("Daniel", 17, "daniel@example.com", 80),
    ("Emma", 22, "emma@example.com", 100),
]


cursor.execute("SELECT COUNT(*) FROM students")
count = cursor.fetchone()[0]

if count == 0:
    cursor.executemany("""
    INSERT INTO students (name, age, email, grade)
    VALUES (?, ?, ?, ?)
    """, students_data)
    conn.commit()

# ---------- ЧАСТЬ 3: ЗАПРОС ДАННЫХ ОТ ПОЛЬЗОВАТЕЛЯ ----------

try:
    min_age = int(input("Введите минимальный возраст для фильтрации студентов: "))
except ValueError:
    print("Неверный ввод. Пожалуйста, введите число.")
    conn.close()
    exit()

cursor.execute("""
SELECT * FROM students WHERE age >= ?
""", (min_age,))

results = cursor.fetchall()

print("\nРезультаты:")
for student in results:
    student_id, name, age, email, grade = student
    print(f"ID: {student_id}, Name: {name}, Age: {age}, Email: {email}, Grade: {grade}")


conn.close()