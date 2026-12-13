import json
import time
from pynput import keyboard
from PySide6.QtWidgets import QLabel, QWidget, QGridLayout, QPushButton
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QCloseEvent

class RecordWindow(QWidget):
    updateLabel = Signal(str)
    def __init__(self):
        super().__init__()
        mainLayout = QGridLayout(self)
        self.setLayout(mainLayout)
        self.setWindowTitle("Macro Recorder Window")

        self.events = [[]]
        self.current = 0
        self.pressTimes = {}
        self.waitTimes = []
        self.newText = ""

        # adding prev macros
        with open("macro.json", "r", encoding="utf-8") as file:
            try:
                self.savedMacros = json.load(file)
            except json.JSONDecodeError:
                self.savedMacros = {}

        macroName = f"m{len(self.savedMacros)+1}"
        self.savedMacros[macroName] = self.events[self.current]

        try:
            with open("macro.json", "r", encoding="utf-8") as file:
                self.savedMacros = json.load(file)
                if not isinstance(self.savedMacros, dict):
                    self.savedMacros = {}
        except (FileNotFoundError, json.JSONDecodeError):
            self.savedMacros = {}

        self.events = [list(events) for events in self.savedMacros.values() if isinstance(events, list)]
        self.events.append([])
        self.current = len(self.events)-1

        # stuff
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

        self.listener = keyboard.Listener( on_press=self.on_press, on_release=self.on_release)
        self.listener.start()

        mainLayout.addWidget(endButton, 2, 0)
        mainLayout.addWidget(resetButton, 2, 1)

    def on_press(self, key):
        # try: self.events[self.current].append({"key":format(key.char), "action": "pressed"}); print(format(key.char), "pressed")
        # except: self.events[self.current].append({"key":format(key), "action": "pressed"}); print(format(key), "pressed")
        if self.listener == None or not self.listener.is_alive():
            self.listener = keyboard.Listener(on_press=self.on_press, on_release=self.on_release)
            self.listener.start()

        keyStr = str(key)
        if (keyStr not in self.pressTimes): self.pressTimes[keyStr] = time.monotonic()

        if len(self.waitTimes) != 0:
            self.waitTimes.append(round(time.monotonic() - self.waitTimes[-1], 4))
            self.waitTimes.pop(-2)
            self.events[self.current].append({"waitTime": self.waitTimes[-1]})

    def on_release(self, key):
        # self.events[self.current].append({"key":format(key), "time": (time.time()- self.timer)})
        # print('{0} released'.format(key))
        # self.newText += f"{self.events[self.current][-1]['key']} + "
        # self.mainLabel.setText(self.newText)
        keyStr = str(key)
        startTime = self.pressTimes.pop(keyStr, time.monotonic())
        duration = round(time.monotonic() - startTime, 4)

        self.waitTimes.append(time.monotonic())

        self.events[self.current].append({"key": keyStr, "time": duration})
        self.newText += f"{keyStr} + "
        self.updateLabel.emit(self.newText)

    def addMacro(self):
        macroName = f"m{len(self.savedMacros) + 1}"

        self.savedMacros[macroName] = self.events[self.current].copy()

        with open("macro.json", "w", encoding="utf-8") as file:
            json.dump(self.savedMacros, file, indent=4)

        self.events.append([])
        self.current += 1

        self.newText = ""
        self.mainLabel.setText(self.newText)

    def resetMacro(self):
        self.events[-1] = []
        self.waitTimes.clear()
        self.pressTimes.clear()
        self.newText = ""
        print(self.events)
        self.mainLabel.setText(self.newText)

    def closeEvent(self, event: QCloseEvent) -> None:
        if self.listener and self.listener.is_alive():
            self.listener.stop()

        event.accept()

# app = QApplication()
# with open("main.qss", "r") as f:
#     _style = f.read()
#     app.setStyleSheet(_style)
# window = RecordWindow()
# window.show()
# app.exec()
