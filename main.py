import os
import sys
import subprocess
import json
from addCode import addCode
from recorder import RecordWindow
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QPushButton, QComboBox, QWidget, QGridLayout, QScrollArea
from PySide6.QtCore import Qt, QTimer
from PySide6.QtSerialPort import QSerialPortInfo

os.chdir(os.path.dirname(os.path.abspath(__file__)))

class MainWindow(QMainWindow):

    def openRecordMacro(self, checked): self.w.show()

    def __init__(self):
        super().__init__()
        self.w = RecordWindow()
        self.setWindowTitle("MacroPad V2")

        container = QWidget()
        self.setCentralWidget(container)
        mainLayout = QGridLayout(container)


        self.options = ["Slack", "KiCad", "FreeCAD", "Browser", "OBS Studio", "Special Keys"]
        self.options2 = [
            ["Home", "Activity", "DMs", "Files", "ToDo s"],
            ["Schematic Editor", "PCB Editor", "Symbol Editor", "Footprint Editor", "Gerber Viewer", "Image Converter", "Calculator Tools", "Drawing Sheet Editor", "Plugin and Content Manager"],
            ["Parametric Body", "Assembly", "2d Draft", "BIM", "Empty File", "Open File"],
            ["Youtube", "Google", "GMail"],
            ["Profile 1", "Profile 2"],
            ["Volume UP", "Volume DOWN", "Mute Volume", "Next Media", "Previous Media", "Pause Media", "Home", "Calculator", "Browser", "Back", "Next", "Scroll UP", "Scroll DOWN"],
            # (list(self.w.savedMacros.keys()))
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

        self.settings = self.buttonFunctions.pop("settings", {})
        self.settings.setdefault("os", "Linux")
        self.settings.setdefault("mode", "Bluetooth")

        header = QLabel("MacroPad V2 Software settings")
        header.setAlignment(Qt.AlignCenter)
        header.setObjectName("header")


        # add buttons function
        addContainer = QWidget()
        addLayout = QGridLayout(addContainer)
        self.addButton = QPushButton("Add Function")
        self.addButton.clicked.connect(self.addbuttons)
        self.buttonOptions = QComboBox()
        self.buttonOptions.addItems(["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10", "RotCCW", "RotCW", "RotButton"])
        self.appOptions = QComboBox()
        self.appOptions.addItems(self.options)
        self.appOptions.currentIndexChanged.connect( lambda i: ( setattr(self, "currentOption", i), self.taskOptions.clear(), self.taskOptions.addItems(self.options2[i]), ) )
        self.taskOptions = QComboBox()
        self.taskOptions.addItems(self.options2[self.currentOption])

        self.os = QComboBox()
        self.os.addItems(["Windows", "MacOS", "Linux"])
        self.os.setCurrentText(self.settings["os"])
        self.os.currentTextChanged.connect(self.saveConfig)
        self.mode = QComboBox()
        self.mode.addItems(["Wired", "Bluetooth"])
        self.mode.setCurrentText(self.settings["mode"])
        self.mode.currentTextChanged.connect(self.saveConfig)

        self.portOptions = QComboBox()
        self.portTimer = QTimer(self)
        self.portTimer.timeout.connect(self.updatePorts)
        self.portTimer.start(1000)
        self.updatePorts()

        addLayout.addWidget(self.os, 3, 1)
        addLayout.addWidget(self.mode, 3, 2)
        addLayout.addWidget(self.addButton, 2, 2)
        addLayout.addWidget(self.buttonOptions, 2, 1)
        addLayout.addWidget(self.appOptions, 1, 1)
        addLayout.addWidget(self.taskOptions, 1, 2)

        recordButton = QPushButton("Record custom Macro")
        recordButton.clicked.connect(self.openRecordMacro)
        addLayout.addWidget(recordButton, 4, 1, 1, 2)
        addLayout.addWidget(self.portOptions, 5, 1, 1, 2)

        buttonContainer = QWidget()
        buttonLayout = QGridLayout(buttonContainer)
        buttonLayout.setAlignment(Qt.AlignCenter)

        uploadButton = QPushButton("Upload")
        uploadButton.clicked.connect(self.uploadProgram)
        uploadButton.setObjectName("uploadButton")
        uploadStatusContainer = QWidget()
        uploadStatusContainer.setObjectName("uplaodStatus")
        self.outputLabel = QLabel()
        self.outputLabel.setWordWrap(True)
        self.outputLabel.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.outputLabel.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.outputScroll = QScrollArea()
        self.outputScroll.setWidgetResizable(True)
        self.outputScroll.setFixedHeight(150)
        self.outputScroll.setWidget(self.outputLabel)
        self.uploadStatusLayout = QVBoxLayout(uploadStatusContainer)
        self.uploadStatusLayout.addWidget(self.outputScroll)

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

        buttonRotCCW = QPushButton("Rotary CCW")
        buttonRotCCW.setObjectName(f"button b11")
        buttonRotCW = QPushButton("Rotary CW")
        buttonRotCW.setObjectName(f"button b12")
        buttonRot = QPushButton("Rotary Button")
        buttonRot.setObjectName("button b13")
        buttonLayout.addWidget(buttonRotCCW, 4, 1)
        buttonLayout.addWidget(buttonRotCW, 4, 2)
        buttonLayout.addWidget(buttonRot, 4, 3)
        self.buttons["b11"] = buttonRotCCW
        self.buttons["b12"] = buttonRotCW
        self.buttons["b13"] = buttonRot

        self.loadButtons()

        mainLayout.addWidget(header, 1, 1, 1, 2)
        mainLayout.addWidget(addContainer, 2, 2)
        mainLayout.addWidget(buttonContainer, 2, 1)
        mainLayout.addWidget(uploadButton, 3, 1, 1, 2)
        mainLayout.addWidget(uploadStatusContainer, 4, 1, 1, 2)

    def updatePorts(self):
        ports = [p.systemLocation() for p in QSerialPortInfo.availablePorts()]
        current = self.portOptions.currentText()
        if ports == [self.portOptions.itemText(i) for i in range(self.portOptions.count())]: return

        self.portOptions.blockSignals(True)
        self.portOptions.clear()
        self.portOptions.addItems(ports)
        if current in ports: self.portOptions.setCurrentText(current)
        self.portOptions.blockSignals(False)

    def saveConfig(self, *args):
        self.settings = {"os": self.os.currentText(), "mode": self.mode.currentText()}
        with open("config.json", "w", encoding="utf-8") as file: json.dump({"settings": self.settings, **self.buttonFunctions}, file, indent=4)

    def addbuttons(self):
        appI = self.appOptions.currentIndex()
        taskI = self.taskOptions.currentIndex()
        btnI = self.buttonOptions.currentIndex()

        app = self.options[appI]
        task = self.options2[appI][taskI]
        task = task.replace(" ", "")
        print(app, task, btnI+1)
        btn = self.buttons.get(f"b{btnI+1}")

        if btn:
            btn.setText(f"{app}\n{task}")
            self.buttonFunctions[f"b{btnI+1}"] = {"app": str(app),"task": str(task)}
            self.saveConfig()
            print("wrote to file")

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

    def uploadProgram(self):
        port = self.portOptions.currentText()
        if not port:
            self.outputLabel.setText("No port selected")
            return

        addCode()
        fqbn = "esp32:esp32:esp32s3:USBMode=default" if self.mode.currentText() == "Wired" else "esp32:esp32:esp32"
        command = ["arduino-cli", "compile", "--upload", "--fqbn", fqbn, "--port", port, "."]
        self.outputLabel.setText("Uploading...")
        self.outputLabel.repaint()
        try:
            result = subprocess.run(command, capture_output=True, text=True, timeout=600)
            self.outputLabel.setText(result.stdout + result.stderr)
        except (FileNotFoundError, subprocess.TimeoutExpired) as e: self.outputLabel.setText(str(e))


app = QApplication(sys.argv)
try:
    with open("main.qss", "r") as f: app.setStyleSheet(f.read())
except FileNotFoundError: print("main.qss not found")
window = MainWindow()
window.show()
app.exec()
