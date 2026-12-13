import subprocess
import json
from pynput import keyboard
from recorder import RecordWindow
from PySide6.QtWidgets import QApplication, QHBoxLayout, QMainWindow, QLabel, QVBoxLayout, QPushButton, QComboBox, QWidget, QGridLayout, QScrollArea
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def openRecordMacro(self, checked): self.w.show()

    def __init__(self):
        super().__init__()
        self.w = RecordWindow()
        self.setWindowTitle("MacroPad V2")

        container = QWidget()
        self.setCentralWidget(container)
        mainLayout = QGridLayout(container)


        self.options = ["Slack", "KiCad", "FreeCAD", "Broswer", "OBS Studio", "Special Keys", "Custom Macros"]
        self.options2 = [
            ["Home", "Activity", "DMs", "Files", "ToDo s"],
            ["Schematic Editor", "PCB Editor", "Symbol Editor", "Footprint Editor", "Gerber Viewer", "Image Converter", "Calculator Tools", "Drawing Sheet Editor", "Plugin and Content Manager"],
            ["Parametric Body", "Assembly", "2d Draft", "BIM", "Empty File", "Open File"],
            ["Youtube", "Google", "GMail"],
            ["Profile 1", "Profile 2"],
            ["Volume UP", "Volume DOWN", "Mute Volume", "Next Media", "Previous Media", "Pause Media", "Home", "Calculator", "Broswer", "Back", "Next", "Scroll UP", "Scroll DOWN"],
            (list(self.w.savedMacros.keys()))
            ]
        self.currentOption = 0
        self.buttonFunctions = {}
        try:
            with open("config.json", "r", encoding="utf-8") as file:
                self.buttonFunctions = json.load(file)
                if not isinstance(self.buttonFunctions, dict):
                    self.buttonFunctions = {}
        except (FileNotFoundError, json.JSONDecodeError):
            self.buttonFunctions = {}

        header = QLabel("MacroPad V2 Software settings")
        header.setAlignment(Qt.AlignCenter)
        header.setObjectName("header")


        # add buttons function
        addContainer = QWidget()
        addLayout = QGridLayout(addContainer)
        self.addButton = QPushButton("Add Function")
        self.addButton.clicked.connect(self.addbuttons)
        self.buttonOptions = QComboBox()
        self.buttonOptions.addItems(["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10", "BRot", "RotCW", "RotCCW"])
        self.appOptions = QComboBox()
        self.appOptions.addItems(self.options)
        self.appOptions.currentIndexChanged.connect( lambda i: ( setattr(self, "currentOption", i), self.taskOptions.clear(), self.taskOptions.addItems(self.options2[i]), ) )
        self.taskOptions = QComboBox()
        self.taskOptions.addItems(self.options2[self.currentOption])

        self.os = QComboBox()
        self.os.addItems(["Windows", "MacOS", "Linux"])
        self.mode = QComboBox()
        self.mode.addItems(["Wired", "Bluetooth"])

        addLayout.addWidget(self.os, 3, 1)
        addLayout.addWidget(self.mode, 3, 2)
        addLayout.addWidget(self.addButton, 2, 2)
        addLayout.addWidget(self.buttonOptions, 2, 1)
        addLayout.addWidget(self.appOptions, 1, 1)
        addLayout.addWidget(self.taskOptions, 1, 2)

        recordButton = QPushButton("Record custom Macro")
        recordButton.clicked.connect(self.openRecordMacro)
        addLayout.addWidget(recordButton, 4, 1, 1, 2)

        buttonContainer = QWidget()
        buttonLayout = QGridLayout(buttonContainer)
        buttonLayout.setAlignment(Qt.AlignCenter)

        uploadButton = QPushButton("Upload")
        uploadButton.clicked.connect(self.uploadPorgram)
        uploadButton.setObjectName("uploadButton")
        uploadStatusContainer = QWidget()
        uploadStatusContainer.setObjectName("uplaodStatus")
        self.outputLabel = QLabel()
        self.outputLabel.setWordWrap(True)
        self.uploadStatusLayout = QVBoxLayout(uploadStatusContainer)
        self.uploadStatusLayout.addWidget(self.outputLabel)

        self.counter = 0

        self.buttons = {}
        for i in range(1, 5):
            for j in range(1, 4):
                if not (j == 1 and i > 2):
                    self.counter += 1
                    button = QPushButton(str(self.counter))
                    button.setObjectName(f"button b{self.counter}")

                    self.buttons[f"b{self.counter}"] = button

                    buttonLayout.addWidget(button, j, i)

        self.loadButtons()

        mainLayout.addWidget(header, 1, 1, 1, 2)
        mainLayout.addWidget(addContainer, 2, 2)
        mainLayout.addWidget(buttonContainer, 2, 1)
        mainLayout.addWidget(uploadButton, 3, 1, 1, 2)
        mainLayout.addWidget(uploadStatusContainer, 4, 1, 1, 2)

    def addbuttons(self):
        appI = self.appOptions.currentIndex()
        taskI = self.taskOptions.currentIndex()
        btnI = self.buttonOptions.currentIndex()

        app = self.options[appI]
        task = self.options2[appI][taskI]
        task = task.replace(" ", "")
        print(app, task, btnI+1)
        btn = self.findChild(QPushButton, f"button b{btnI+1}")

        if btn:
            btn.setText(f"{app}\n{task}")
            self.buttonFunctions[f"b{btnI+1}"] = {"app": str(app),"task": str(task)}
            print(self.buttonFunctions)
            with open("config.json", "w", encoding="utf-8") as file:
                json.dump(self.buttonFunctions, file, indent=4)
                print(self.buttonFunctions)
                print("wrote to file")


        # lines = file.read_text().splitlines()
        # if 0 < lineb1 <= len(lines):
        #     lines[lineb1-1] = new_line
        #
        # file.write_text("\n".join(lines)+"\n")

    def loadButtons(self):
        print("Loading buttons...")

        for btn, data in self.buttonFunctions.items():

            button = self.buttons.get(btn)

            if button:
                button.setText(
                    f"{data.get('app', '')}\n{data.get('task', '')}"
                )
                print(f"Loaded {btn}")
            else:
                print(f"Button not found: {btn}")

    def uploadPorgram(self):
        command = "arduino-cli compile -b esp32:esp32:esp32s3"
        commandUpload = "arduino-cli compile --upload --fqbn esp32:esp32:esp32 --port /dev/ttyUSB0"
        output = subprocess.check_output(command, shell=True, text=True)
        

app = QApplication()
with open("main.qss", "r") as f:
    _style = f.read()
    app.setStyleSheet(_style)
window = MainWindow()
window.show()
app.exec()
