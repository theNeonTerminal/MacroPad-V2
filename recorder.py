import json
import time
from pynput import keyboard
from PySide6.QtWidgets import QLabel, QWidget, QGridLayout, QPushButton
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QCloseEvent, QShowEvent

class RecordWindow(QWidget):
    updateLabel = Signal(str)
    def __init__(self):
        super().__init__()
        mainLayout = QGridLayout(self)
        self.setLayout(mainLayout)
        self.setWindowTitle("Macro Recorder Window")

        self.pressTimes = {}
        self.lastRelease = None
        self.newText = ""
        self.listener = None

        # adding prev macros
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
        self.mainLabel.setWordWrap(True)
        endButton = QPushButton("Save Macro")
        resetButton = QPushButton("Reset Macro")
        resetButton.clicked.connect(self.resetMacro)
        endButton.clicked.connect(self.addMacro)

        self.updateLabel.connect(self.mainLabel.setText)

        mainLayout.addWidget(self.mainLabel, 0, 0, 1, 2)

        warning = QLabel("Recording isnt supported yet and wont appear in menu")
        warning.setAlignment(Qt.AlignCenter)
        warning.setWordWrap(True)
        mainLayout.addWidget(warning, 3, 0, 1, 2)

        mainLayout.addWidget(endButton, 2, 0)
        mainLayout.addWidget(resetButton, 2, 1)

    def showEvent(self, event: QShowEvent) -> None:
        if self.listener is None or not self.listener.is_alive():
            self.listener = keyboard.Listener(on_press=self.on_press, on_release=self.on_release)
            self.listener.start()

        event.accept()

    def on_press(self, key):
        keyStr = str(key)
        if keyStr in self.pressTimes: return

        now = time.monotonic()
        self.pressTimes[keyStr] = now
        if self.lastRelease is not None: self.events[self.current].append({"waitTime": round(now - self.lastRelease, 4)})

    def on_release(self, key):
        keyStr = str(key)
        now = time.monotonic()
        startTime = self.pressTimes.pop(keyStr, now)
        duration = round(now - startTime, 4)

        self.lastRelease = now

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

        self.pressTimes.clear()
        self.lastRelease = None
        self.newText = ""
        self.mainLabel.setText(self.newText)

    def resetMacro(self):
        self.events[self.current] = []
        self.lastRelease = None
        self.pressTimes.clear()
        self.newText = ""
        self.mainLabel.setText(self.newText)

    def closeEvent(self, event: QCloseEvent) -> None:
        if self.listener and self.listener.is_alive():
            self.listener.stop()

        event.accept()
