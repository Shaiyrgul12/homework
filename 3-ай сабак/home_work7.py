
CREATE TABLE notes (
   id INTEGER PRIMARY KEY AUTOINCREMENT,
   title TEXT NOT NULL,
   content TEXT,
   created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QListWidget, QLineEdit, QTextEdit, QPushButton, QMessageBox
)


class NoteManager(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер Заметок")
        self.setGeometry(100, 100, 800, 400)

        self.connect_db()
        self.init_ui()
        self.load_notes()

    def connect_db(self):
        """Создание базы и таблицы"""
        self.conn = sqlite3.connect("notes.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()

    def init_ui(self):
       
        main_layout = QHBoxLayout()
        self.setLayout(main_layout)

        
        self.notes_list = QListWidget()
        self.notes_list.itemClicked.connect(self.load_selected_note)
        main_layout.addWidget(self.notes_list, 1)

       
        right_layout = QVBoxLayout()

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Заголовок")
        self.content_input = QTextEdit()

        self.add_button = QPushButton("Добавить")
        self.save_button = QPushButton("Сохранить")
        self.delete_button = QPushButton("Удалить")

        
        self.add_button.clicked.connect(self.add_note)
        self.save_button.clicked.connect(self.save_note)
        self.delete_button.clicked.connect(self.delete_note)

       
        right_layout.addWidget(self.title_input)
        right_layout.addWidget(self.content_input)
        right_layout.addWidget(self.add_button)
        right_layout.addWidget(self.save_button)
        right_layout.addWidget(self.delete_button)

        main_layout.addLayout(right_layout, 2)

    def load_notes(self):
        
        self.notes_list.clear()
        self.cursor.execute("SELECT id, title FROM notes ORDER BY created_at DESC")
        self.notes = self.cursor.fetchall()  # [(id, title), ...]
        for note in self.notes:
            self.notes_list.addItem(f"{note[0]}: {note[1]}")

    def load_selected_note(self):
        
        selected_item = self.notes_list.currentItem()
        if selected_item:
            note_id = int(selected_item.text().split(":")[0])
            self.cursor.execute("SELECT title, content FROM notes WHERE id = ?", (note_id,))
            note = self.cursor.fetchone()
            if note:
                self.title_input.setText(note[0])
                self.content_input.setText(note[1])
                self.current_note_id = note_id
            else:
                self.current_note_id = None

    def add_note(self):
        
        title = self.title_input.text().strip()
        content = self.content_input.toPlainText().strip()

        if not title:
            QMessageBox.warning(self, "Ошибка", "Заголовок не может быть пустым.")
            return

        self.cursor.execute("INSERT INTO notes (title, content) VALUES (?, ?)", (title, content))
        self.conn.commit()
        self.clear_inputs()
        self.load_notes()

    def save_note(self):
        
        if not hasattr(self, 'current_note_id') or self.current_note_id is None:
            QMessageBox.warning(self, "Ошибка", "Сначала выберите заметку.")
            return

        title = self.title_input.text().strip()
        content = self.content_input.toPlainText().strip()

        if not title:
            QMessageBox.warning(self, "Ошибка", "Заголовок не может быть пустым.")
            return

        self.cursor.execute(
            "UPDATE notes SET title = ?, content = ? WHERE id = ?",
            (title, content, self.current_note_id)
        )
        self.conn.commit()
        self.load_notes()

    def delete_note(self):
        """Удаление выбранной заметки"""
        if not hasattr(self, 'current_note_id') or self.current_note_id is None:
            QMessageBox.warning(self, "Ошибка", "Сначала выберите заметку.")
            return

        reply = QMessageBox.question(
            self, "Удалить?",
            "Вы уверены, что хотите удалить заметку?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.cursor.execute("DELETE FROM notes WHERE id = ?", (self.current_note_id,))
            self.conn.commit()
            self.clear_inputs()
            self.load_notes()
            self.current_note_id = None

    def clear_inputs(self):
        """Очистить поля ввода"""
        self.title_input.clear()
        self.content_input.clear()
        self.notes_list.clearSelection()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NoteManager()
    window.show()
    sys.exit(app.exec())
