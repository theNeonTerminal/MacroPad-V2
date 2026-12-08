from pathlib import Path
import subprocess
import json
from pynput import keyboard
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QPushButton, QComboBox, QWidget, QGridLayout, QScrollArea
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("MacroPad V2")

        container = QWidget()
        self.setCentralWidget(container)
        mainLayout = QGridLayout(container)

        header = QLabel("MacroPad V2 Software settings")
        header.setAlignment(Qt.AlignCenter)
        header.setObjectName("header")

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

        # macros = []
        # with open("macro.json", "r", encoding='utf-8') as file:
        #     data = json.load(file)
        #     macros.append(data)
        # print(macros[0]["m1"])

        options = ["Slack", "KiCad", "FreeCAD", "Web Broswer", "OBS Studio"]
        options2 = [
            ["Home", "Activity", "DMs", "Files", "ToDo s"],
            ["Schematic Editor", "PCB Editor", "Symbol Editor", "Footprint Editor", "Gerber Viewer", "Image Converter", "Caculator Tools", "Drawing Sheet Editor", "Plugin and Content Manager"],
            ["Parametric Body", "Assembly", "2d Draft", "BIM/Architecture", "Empty File", "Open File"],
            ["Youtube", "Google", "GMail"],
            ["Profile 1", "Profile 2"],
            ]

        currentOption = ""

        for i in range(len(options)):
            option = QComboBox()
            label = QLabel(options[i])
            option.addItems(options2[i])
            option.currentTextChanged.connect(self.addbuttons)
            optionsLayout.addWidget(label)
            optionsLayout.addWidget(option)

        recordButton = QPushButton("Record custom Macro")
        recordButton.clicked.connect(self.openRecordMacro)
        optionsLayout.addWidget(recordButton)

        buttonContainer = QWidget()
        buttonLayout = QGridLayout(buttonContainer)
        buttonLayout.setAlignment(Qt.AlignCenter)

        uploadButton = QPushButton("Upload")
        uploadButton.clicked.connect(self.uploadPorgram)
        uploadButton.setObjectName("uploadButton")
        uploadStatusContainer = QWidget()
        uploadStatusContainer.setObjectName("uplaodStatus")
        self.uploadStatusLayout = QVBoxLayout(uploadStatusContainer)

        for i in range(1,4+1):
            for j in range(1,3+1):
                if not (j == 1 and i > 2):
                    button = QPushButton("X")
                    button.setObjectName("button")
                    buttonLayout.addWidget(button, j, i)

        mainLayout.addWidget(header, 1, 1)
        mainLayout.addWidget(optionsContainer, 1, 2, 4, 2)
        mainLayout.addWidget(buttonContainer, 2, 1)
        mainLayout.addWidget(uploadButton, 3, 1)
        mainLayout.addWidget(uploadStatusContainer, 4, 1)

    def addbuttons(self):
        configJSON = Path("./config.json")
        
        # lines = file.read_text().splitlines()
        # if 0 < lineb1 <= len(lines):
        #     lines[lineb1-1] = new_line
        #
        # file.write_text("\n".join(lines)+"\n")

    def uploadPorgram(self):
        command = "arduino-cli compile -b esp32:esp32:esp32s3"
        commandUpload = "arduino-cli compile --upload --fqbn esp32:esp32:esp32 --port /dev/ttyUSB0"
        output = subprocess.check_output(command, shell=True, text=True)
        outputLabel = QLabel(str(output))
        outputLabel.setWordWrap(True)
        self.uploadStatusLayout.addWidget(outputLabel)

    def openRecordMacro(self, checked):
        self.w = RecordWindow()
        self.w.show()

class RecordWindow(QWidget):
    def __init__(self):
        super().__init__()
        mainLayout = QGridLayout(self)
        self.setLayout(mainLayout)

        self.showMacro()
        mainLabel = QLabel("Record Macro")
        mainLabel.setAlignment(Qt.AlignCenter)
        endButton = QPushButton("End Macro")
        resetButton = QPushButton("Reset Macro")

        mainLayout.addWidget(mainLabel, 0, 0, 1, 2)

        mainLayout.addWidget(endButton, 2, 0)
        mainLayout.addWidget(resetButton, 2, 1)

    def showMacro(self):
        self.listener = keyboard.Listener(on_press=self.on_press, on_release=self.on_release)
        self.listener.start()

    def on_press(key):
        try: print('alphanumeric key {0} pressed'.format(key.char))
        except AttributeError: print('special key {0} pressed'.format(key))

    def on_release(key):
        print('{0} released'.format(key))
        if key == keyboard.Key.esc: return False

app = QApplication()
with open("main.qss", "r") as f:
    _style = f.read()
    app.setStyleSheet(_style)
window = MainWindow()
window.show()
app.exec()
