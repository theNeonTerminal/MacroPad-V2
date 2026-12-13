import time
import json

contents = {}
os = 7
usb = 1

def addCode():

    with open("config.json", "r", encoding="utf-8") as file:
        contents = json.load(file)
        print(contents)

    filePath = "mapping.h"

    lines = [26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 21, 22, 23]

    line = {}
    functionInCode = ""

    for i in contents:
        app = contents[i]
        print(app, i)
        app['task'] = app['task'].replace(" ", "")
        app['app'] = app['app'].replace(" ", "")

        functionInCode = ""

        if app['app'] == "":functionInCode = ""
        elif app['app'] == "OBSStudio" and app['task'] == "Profile1": functionInCode = "openOBS_1()"
        elif app['app'] == "OBSStudio" and app['task'] == "Profile2":functionInCode = "openOBS_2()"

        elif app['app'] == "SpecialKeys":
            if app['task'] == "VolumeUP": functionInCode = "Keyboard.write(KEY_MEDIA_VOLUME_UP)"
            elif app['task'] == "VolumeDOWN": functionInCode = "Keyboard.write(KEY_MEDIA_VOLUME_DOWN)"
            elif app['task'] == "MuteVolume": functionInCode = "Keyboard.write(KEY_MEDIA_MUTE)"
            elif app['task'] == "PreviousMedia": functionInCode = "Keyboard.write(KEY_MEDIA_PREVIOUS_TRACK)"
            elif app['task'] == "NextMedia": functionInCode = "Keyboard.write(KEY_MEDIA_NEXT_TRACK)"
            elif app['task'] == "PauseMedia": functionInCode = "Keyboard.write(KEY_MEDIA_PLAY_PAUSE)"
            elif app['task'] == "Home": functionInCode = "Keyboard.write(KEY_MEDIA_WWW_HOME)"
            elif app['task'] == "Calculator" or app['task'] == "Caculator": functionInCode = "Keyboard.write(KEY_MEDIA_CALCULATOR)"
            elif app['task'] == "Browser" or app['task'] == "Broswer": functionInCode = "Keyboard.write(KEY_MEDIA_WWW_SEARCH)"
            elif app['task'] == "Back": functionInCode = "Keyboard.write(KEY_MEDIA_WWW_BACK)"
            elif app['task'] == "ScrollUP": functionInCode = "Keyboard.write(KEY_UP_ARROW)"
            elif app['task'] == "ScrollDOWN": functionInCode = "Keyboard.write(KEY_DOWN_ARROW)"

        else:
            functionInCode = f"open{app['app']}{app['task']}()"

        print(functionInCode, i)

        for j in range(10):

            if f"b{j+1}" == str(i):

                line[f"b{j+1}"] = f"void b{j+1}() {{ {functionInCode}; }}"

    for j in line:
        btnI = int(j[1:]) - 1
        writeLine(filePath, lines[btnI], line[j])

    print(line)


def writeLine(filePath, lineNumber, newLine):
    with open(filePath, "r", encoding="utf-8") as file: lines = file.readlines()
    if 1 <= lineNumber <= len(lines): lines[lineNumber - 1] = newLine + "\n"

    else:
        print("Invalid line number:", lineNumber)
        return

    with open(filePath, "w", encoding="utf-8") as file: file.writelines(lines)

addCode()
