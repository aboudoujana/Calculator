import sys, re
from PySide6.QtWidgets import (
    QMainWindow, QApplication, QWidget,
    QVBoxLayout, QLineEdit, QPushButton,
    QGridLayout, QLabel, QHBoxLayout
)
from PySide6.QtGui import QIcon
from PySide6.QtCore import Qt, QDateTime, QTimer
from simpleeval import simple_eval, InvalidExpression

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.setFixedSize(400, 600)
        self.setWindowIcon(QIcon("/home/aboudoujana/Desktop/My Projects/Calculator/stuff/calculator.png"))
        self.math_display = QLineEdit()
        self.show_result = QLabel("Result: ")
        self.show_time = QLabel()
        self.grid_layout = QGridLayout()
        self.vertical_layout = QVBoxLayout()
        self.time_and_result_layout = QHBoxLayout()
        self.timer = QTimer()
        self.keys = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["±", "0", ".", "="]
            ]
        self.special_buttons = ["C", "⌫", "=", "±"]
        self.buttons = {}
        self.init_ui()

    def init_ui(self):
        for row_index, row in enumerate(self.keys):
            for col_index, key in enumerate(row):
                button = QPushButton(key)
                self.buttons[key] = button
                button.setFixedSize(80, 70)
                self.grid_layout.addWidget(button, row_index, col_index)
                button.clicked.connect(lambda checked=False, value=key: self.append_to_display(value))
        self.vertical_layout.addWidget(self.math_display)
        self.time_and_result_layout.addWidget(self.show_time)
        self.time_and_result_layout.addWidget(self.show_result)
        self.vertical_layout.addLayout(self.time_and_result_layout)
        self.vertical_layout.addLayout(self.grid_layout)
        self.setLayout(self.vertical_layout)
        self.vertical_layout.setSpacing(15)
        self.vertical_layout.setContentsMargins(10, 15, 10, 15)
        self.grid_layout.setSpacing(10)
        self.math_display.setFixedSize(376, 80)
        self.time_and_result_layout.setSpacing(10)
        self.show_time.setFixedSize(185, 70)
        self.show_result.setFixedSize(185, 70)
        self.math_display.setPlaceholderText("Enter your calculations here: ")
        self.setStyleSheet("""
QWidget{
background-color: #080B14;
}
QLineEdit{
color: #00FFFF; background-color: #080B14; border: 2px solid #0066FF; border-radius: 12px;
font-family: Arial; font-size: 22px; font-weight: bold;
}
QLabel{
color: #FF00A8; background-color: #101525; border: 2px solid #8A2BE2; border-radius: 12px;
font-family: Arial; font-size: 22px; font-weight: bold;
}
QPushButton{
color: #E6F7FF; background-color: #181D35; border: 2px solid #8A2BE2; border-radius: 12px;
font-family: Arial; font-size: 22px; font-weight: bold;
}
QPushButton:hover{
background-color: #8A2BE2;
}
QPushButton:pressed{
color: #FFFFFF; background-color: #C90086; border-color: #FF00A8;
}
""")
        self.show_result.setAlignment(Qt.AlignCenter)
        self.show_time.setAlignment(Qt.AlignCenter)
        self.vertical_layout.setSpacing(15)
        self.timer.start(1000)
        self.buttons["="].clicked.connect(self.calculate_result)
        self.buttons["C"].clicked.connect(self.clear_display)
        self.buttons["⌫"].clicked.connect(self.backspace)
        self.buttons["±"].clicked.connect(self.negate)
        self.timer.timeout.connect(self.update_time)
        self.update_time()

    def append_to_display(self, value):
        if value not in self.special_buttons:
            if self.math_display.text() == "⚠️ Sorry, cannot evaluate empty string!" or self.math_display.text() == "⚠️ Sorry, cannot divide by zero!" or self.math_display.text() == "⚠️ Sorry, Invalid syntax!":
                self.math_display.setReadOnly(False)
                self.math_display.setText(value)
            else:
                current_text = self.math_display.text()
                self.math_display.setText(current_text + value)

    def calculate_result(self):
        try:
            calculation = self.math_display.text()
            result = simple_eval(calculation)
            self.show_result.setText(str(result))
        except InvalidExpression:
            self.math_display.setText("⚠️ Sorry, cannot evaluate empty string!")
            self.math_display.setReadOnly(True)
        except ZeroDivisionError:
            self.math_display.setText("⚠️ Sorry, cannot divide by zero!")
            self.math_display.setReadOnly(True)
        except SyntaxError:
            self.math_display.setText("⚠️ Sorry, Invalid syntax!")
            self.math_display.setReadOnly(True)
    def clear_display(self):
        self.math_display.setText("")
        self.show_result.setText("")
        self.math_display.setPlaceholderText("Enter your calculations here: ")
        self.show_result.setText("Result: ")
        
    def backspace(self):
        if self.math_display.text() != "":
            current_text = self.math_display.text()
            nums = [i for i in current_text]
            nums.pop()
            self.math_display.setText("".join(nums))

    def negate(self):
        text = self.math_display.text()
        cursor = self.math_display.cursorPosition()
        for match in re.finditer(r"-?\d+(?:\.\d+)?", text):
            if match.start() <= cursor <= match.end():
                number = match.group()
                if number.startswith("-"):
                    new_number = number[1:]
                else:
                    new_number = "-" + number
                text = text[:match.start()] + new_number + text[match.end():]
                self.math_display.setText(text)
                return
        
    def update_time(self):
        current_time = QDateTime.currentDateTime().toString("HH:mm:ss AP")
        self.show_time.setText(current_time)


def main():
    calculator = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(calculator.exec())


if __name__ == "__main__":
    main()