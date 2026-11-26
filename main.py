from pathlib import PurePosixPath
import subprocess
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QComboBox, QWidget, QGridLayout
from PySide6.QtCore import QWaitCondition, Qt

options = ["Zoom", ""]

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("MacroPad V2")

        container = QWidget()
        self.setCentralWidget(container)
        mainLayout = QGridLayout(container)

        header = QLabel("MacroPad V2 Software settings")
        header.setAlignment(Qt.AlignCenter)

        buttonContainer = QWidget()
        buttonLayout = QGridLayout(buttonContainer)
        buttonLayout.setAlignment(Qt.AlignCenter)

        for i in range(1,4+1):
            for j in range(1,3+1):
                if not (j == 1 and i > 2):
                    button = QPushButton(str(i+j-1))
                    buttonLayout.addWidget(button, j, i)

        mainLayout.addWidget(header)
        mainLayout.addWidget(buttonContainer)


app = QApplication()
with open("main.qss", "r") as f:
    _style = f.read()
    app.setStyleSheet(_style)
window = MainWindow()
window.show()
app.exec()
