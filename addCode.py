import json
import re

filePath = "mapping.h"
media = {"VolumeUP": "MEDIA_VOLUME_UP", "VolumeDOWN": "MEDIA_VOLUME_DOWN", "MuteVolume": "MEDIA_MUTE", "NextMedia": "MEDIA_NEXT", "PreviousMedia": "MEDIA_PREVIOUS", "PauseMedia": "MEDIA_PLAY_PAUSE", "Home": "MEDIA_WWW_HOME", "Calculator": "MEDIA_CALCULATOR", "Caculator": "MEDIA_CALCULATOR", "Browser": "MEDIA_WWW_SEARCH", "Broswer": "MEDIA_WWW_SEARCH", "Back": "MEDIA_WWW_BACK"}
keys = {"ScrollUP": "KEY_UP_ARROW", "ScrollDOWN": "KEY_DOWN_ARROW"}

def getFunction(app, task):
    app = app.replace(" ", "")
    task = task.replace(" ", "")

    if app == "": return ""
    if app == "OBSStudio" and task == "Profile1": return "openOBS_1()"
    if app == "OBSStudio" and task == "Profile2": return "openOBS_2()"
    if app == "SpecialKeys":
        if task in media: return f"media({media[task]})"
        if task in keys: return f"Keyboard.write({keys[task]})"
        if task == "Next": return "forwardPage()"
        return ""

    return f"open{app}{task}()"

def addCode():
    with open("config.json", "r", encoding="utf-8") as file: contents = json.load(file)

    settings = contents.pop("settings", {})
    osName = settings.get("os", "Linux")
    usb = 1 if settings.get("mode", "Wired") == "Wired" else 0

    lines = []
    for j in range(1, 14):
        data = contents.get(f"b{j}", {})
        functionInCode = getFunction(data.get("app", ""), data.get("task", ""))
        lines.append(f"void b{j}() {{ {functionInCode}; }}" if functionInCode else f"void b{j}() {{}}")

    with open(filePath, "r", encoding="utf-8") as file: code = file.read()

    code = re.sub(r"#define USE_USB \d", f"#define USE_USB {usb}", code)
    code = re.sub(r'const char\* OS = "[^"]*";', f'const char* OS = "{osName}";', code)
    code = re.sub(r"(// BEGIN BUTTONS\n).*?(// END BUTTONS)", lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2), code, flags=re.S)

    with open(filePath, "w", encoding="utf-8") as file: file.write(code)

if __name__ == "__main__": addCode()
