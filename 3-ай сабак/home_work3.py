
import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QComboBox,
    QCheckBox,
    QPushButton,
)


class FeedbackForm(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Форма обратной связи")
        self.setGeometry(100, 100, 400, 250)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Введите имя")

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Введите email")

        
        self.message_type = QComboBox()
        self.message_type.addItems(["Вопрос", "Отзыв", "Жалоба"])

       
        self.agree_checkbox = QCheckBox("Согласен с условиями")

       
        self.submit_button = QPushButton("Отправить")
        self.submit_button.clicked.connect(self.handle_submit)

        
        self.result_label = QLabel("")

        
        layout = QVBoxLayout()
        layout.addWidget(self.name_input)
        layout.addWidget(self.email_input)
        layout.addWidget(self.message_type)
        layout.addWidget(self.agree_checkbox)
        layout.addWidget(self.submit_button)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def handle_submit(self):
        name = self.name_input.text().strip()
        email = self.email_input.text().strip()
        message_type = self.message_type.currentText()
        is_agreed = self.agree_checkbox.isChecked()

        if not is_agreed:
            self.result_label.setText("Вы должны согласиться с условиями!")
        else:
            result = (
                f"Имя: {name} | Email: {email} | Тип: {message_type} | Согласие: Да"
            )
            self.result_label.setText(result)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FeedbackForm()
    window.show()
    sys.exit(app.exec())