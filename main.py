from pathlib import Path
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QComboBox, QWidget, QGridLayout, QListWidget, QScrollArea
from PySide6.QtCore import QWaitCondition, Qt
from PySide6.QtGui import QDrag


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("MacroPad V2")

        container = QWidget()
        self.setCentralWidget(container)
        mainLayout = QGridLayout(container)

        header = QLabel("MacroPad V2 Software settings")
        header.setAlignment(Qt.AlignCenter)

        # options = QListWidget()
        optionsContainer = QWidget()
        optionsMainLayout = QVBoxLayout(optionsContainer)

        scroll = QScrollArea()
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setWidgetResizable(True)

        scrollContent = QWidget()
        optionsLayout = QVBoxLayout(scrollContent)
        scroll.setWidget(scrollContent)
        optionsMainLayout.addWidget(scroll)

        options = ["Slack", "KiCad", "FreeCAD", "QtDesigner", "Web Broswer", "OBS Studio", "Arin", "Also Arin", "SOumya", "SOumya life", "a", "b", "arin the pal", "soumya the ghosh", "s"]
        counterAppsButton = 0

        for i in options:
            option = QComboBox()
            label = QLabel(i)
            option.addItems(["A", "B", "C", "D"])
            # option.addItems([i])
            option.currentTextChanged.connect(self.addbuttons)
            optionsLayout.addWidget(label)
            optionsLayout.addWidget(option)

        buttonContainer = QWidget()
        buttonLayout = QGridLayout(buttonContainer)
        buttonLayout.setAlignment(Qt.AlignCenter)

        for i in range(1,4+1):
            for j in range(1,3+1):
                if not (j == 1 and i > 2):
                    counterAppsButton+=1
                    button = QPushButton(str(counterAppsButton))
                    buttonLayout.addWidget(button, j, i)

        mainLayout.addWidget(header, 1, 1)
        mainLayout.addWidget(optionsContainer, 1, 2, 2, 2)
        # mainLayout.addWidget(optionsContainer, 1, 2, 2, 2, 2, 3, 2, 4)
        mainLayout.addWidget(buttonContainer, 2,1)

    def addbuttons(self):
        file = Path("./MacroPad-V2.ino")
        print(file.read_text())

app = QApplication()
with open("main.qss", "r") as f:
    _style = f.read()
    app.setStyleSheet(_style)
window = MainWindow()
window.show()
app.exec()
