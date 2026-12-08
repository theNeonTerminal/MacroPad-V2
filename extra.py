import json
import time
from pynput import keyboard
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QPushButton, QComboBox, QWidget, QGridLayout, QScrollArea
from PySide6.QtCore import Qt, Signal

class RecordWindow(QWidget):
    updateLabel = Signal(str)
    def __init__(self):
        super().__init__()
        mainLayout = QGridLayout(self)
        self.setLayout(mainLayout)

        self.events = [[]]
        self.current = 0
        self.pressTimes = {}
        self.newText = ""

        self.mainLabel = QLabel("Record Macro")
        self.mainLabel.setAlignment(Qt.AlignCenter)
        endButton = QPushButton("Save Macro")
        resetButton = QPushButton("Reset Macro")
        resetButton.clicked.connect(self.resetMacro)
        endButton.clicked.connect(self.addMacro)
        
        self.updateLabel.connect(self.mainLabel.setText)

        mainLayout.addWidget(self.mainLabel, 0, 0, 1, 2)
        self.mainLabel.setText(str(self.events[0]))
        self.mainLabel.setWordWrap(True)

        self.listener = keyboard.Listener(on_press=self.on_press, on_release=self.on_release)
        self.listener.start()

        mainLayout.addWidget(endButton, 2, 0)
        mainLayout.addWidget(resetButton, 2, 1)

    def on_press(self, key):
        # try: self.events[self.current].append({"key":format(key.char), "action": "pressed"}); print(format(key.char), "pressed")
        # except: self.events[self.current].append({"key":format(key), "action": "pressed"}); print(format(key), "pressed")
        keyStr = str(key)
        if (keyStr not in self.pressTimes): self.pressTimes[keyStr] = time.time()

    def on_release(self, key):
        # self.events[self.current].append({"key":format(key), "time": (time.time()- self.timer)})
        # print('{0} released'.format(key))
        # self.newText += f"{self.events[self.current][-1]['key']} + "
        # self.mainLabel.setText(self.newText)
        keyStr = str(key)
        startTime = self.pressTimes.pop(keyStr, time.time())
        duration = round(time.time() - startTime, 4)

        self.events[self.current].append({"key": keyStr, "time": duration})
        self.newText += f"{keyStr} + "
        self.updateLabel.emit(self.newText)

    def addMacro(self):
        with open("macro.json", "r", encoding="utf-8") as file:
            try:
                savedMacros = json.load(file)
            except json.JSONDecodeError:
                savedMacros = {}

        macroName = f"m{len(savedMacros)+1}"
        savedMacros[macroName] = self.events[self.current]

        with open("macro.json", "w", encoding="utf-8") as file:
            json.dump(savedMacros, file, indent=4)
        self.events.append([])
        self.current += 1
        self.newText = ""
        self.mainLabel.setText(self.newText)

    def resetMacro(self):
        self.events[-1] = []
        self.newText = ""
        self.mainLabel.setText(self.newText)

app = QApplication()
with open("main.qss", "r") as f:
    _style = f.read()
    app.setStyleSheet(_style)
window = RecordWindow()
window.show()
app.exec()
