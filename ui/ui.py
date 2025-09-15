# ui/ui.py
from PyQt6.QtWidgets import QWidget, QPushButton, QVBoxLayout, QLineEdit

from logic.logic import handle_input


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inputer")
        self.resize(400, 300)
        #copy of imports
        layout = QVBoxLayout()
        #setting
        self.input_f = QLineEdit()
        self.button = QPushButton('Press me')

        #
        layout.addWidget(self.input_f)
        layout.addWidget(self.button)
        self.setLayout(layout)

     #Connectings

        def current_text():
            text = self.input_f.text()
            handle_input(text)

        self.button.clicked.connect(current_text)