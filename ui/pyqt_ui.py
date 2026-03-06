import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLabel
import threading
from assistant_core.assistant import Assistant


class AssistantUI(QWidget):

    def __init__(self):
        super().__init__()

        self.assistant = Assistant()

        self.setWindowTitle("Voice Assistant")

        self.status = QLabel("Assistant stopped")

        self.start_button = QPushButton("Start Assistant")
        self.start_button.clicked.connect(self.start_assistant)

        layout = QVBoxLayout()
        layout.addWidget(self.status)
        layout.addWidget(self.start_button)

        self.setLayout(layout)

    def start_assistant(self):

        self.status.setText("Assistant running")

        thread = threading.Thread(target=self.assistant.start)
        thread.daemon = True
        thread.start()


app = QApplication(sys.argv)

window = AssistantUI()
window.show()

sys.exit(app.exec())