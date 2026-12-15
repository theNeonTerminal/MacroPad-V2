#pragma once
#include <Arduino.h>
#include <memory>
#include <ratio>

#define USE_USB 0
const char* OS = "Linux";

#if USE_USB
  #include "USB.h"
  #include "USBHIDKeyboard.h"
  #include "USBHIDConsumerControl.h"

  USBHIDKeyboard Keyboard;
  USBHIDConsumerControl Consumer;

  #define MEDIA_VOLUME_UP 0x00E9
  #define MEDIA_VOLUME_DOWN 0x00EA
  #define MEDIA_MUTE 0x00E2
  #define MEDIA_NEXT 0x00B5
  #define MEDIA_PREVIOUS 0x00B6
  #define MEDIA_PLAY_PAUSE 0x00CD
  #define MEDIA_WWW_HOME 0x0223
  #define MEDIA_CALCULATOR 0x0192
  #define MEDIA_WWW_SEARCH 0x0221
  #define MEDIA_WWW_BACK 0x0224

  void media(uint16_t key) { Consumer.press(key); Consumer.release(); }
#else
  #include <BleKeyboard.h>

  BleKeyboard Keyboard("MacroPAD V2", "theNeonTerminal", 0);

  #define MEDIA_VOLUME_UP KEY_MEDIA_VOLUME_UP
  #define MEDIA_VOLUME_DOWN KEY_MEDIA_VOLUME_DOWN
  #define MEDIA_MUTE KEY_MEDIA_MUTE
  #define MEDIA_NEXT KEY_MEDIA_NEXT_TRACK
  #define MEDIA_PREVIOUS KEY_MEDIA_PREVIOUS_TRACK
  #define MEDIA_PLAY_PAUSE KEY_MEDIA_PLAY_PAUSE
  #define MEDIA_WWW_HOME KEY_MEDIA_WWW_HOME
  #define MEDIA_CALCULATOR KEY_MEDIA_CALCULATOR
  #define MEDIA_WWW_SEARCH KEY_MEDIA_WWW_SEARCH
  #define MEDIA_WWW_BACK KEY_MEDIA_WWW_BACK

  void media(const MediaKeyReport key) { Keyboard.write(key); }
#endif

const int numberOfButtons = 10;
const int8_t buttons[numberOfButtons] = {15, 16, 17, 18, 19, 21, 22, 23, 4, 5};
bool detectButtonPress(uint8_t pin) { // Simple function to detect keystrokes
    static unsigned long lastTrigger[40] = {0};
    static bool wasPressed[40] = {false};

    const unsigned long repeatInterval = 300;

    if (pin >= 40) return false;

    bool pressed = (digitalRead(pin) == LOW);

    if (!pressed) {
        wasPressed[pin] = false;
        return false;
    }

    // First press
    if (!wasPressed[pin]) {
        wasPressed[pin] = true;
        lastTrigger[pin] = millis();
        return true;
    }

    // Repeated triggers while held
    if (millis() - lastTrigger[pin] >= repeatInterval) {
        lastTrigger[pin] = millis();
        return true;
    }

    return false;
}

// Predefined Functions
void openMenuLinux() { Keyboard.press(KEY_LEFT_GUI); delay(50); Keyboard.releaseAll(); delay(1000); }
void openMenuMac() { Keyboard.press(KEY_LEFT_GUI); Keyboard.press(' '); delay(50); Keyboard.releaseAll(); delay(1000); }
void openMenuWindows() { Keyboard.press(KEY_LEFT_GUI); delay(50); Keyboard.releaseAll(); delay(1000); }
void checkOS() { if (strcmp(OS, "Linux") == 0) openMenuLinux(); else if (strcmp(OS, "Windows") == 0) openMenuWindows(); else if (strcmp(OS, "MacOS") == 0) openMenuMac(); }
void launch(const char* name, int wait) { checkOS(); Keyboard.print(name); delay(500); Keyboard.write(KEY_RETURN); delay(wait); }
void forwardPage() { Keyboard.press(KEY_LEFT_ALT); Keyboard.press(KEY_RIGHT_ARROW); delay(50); Keyboard.releaseAll(); }

// KiCad Functions
void openKiCad() { launch("kicad", 1500); }
void openKiCadSchematicEditor() { launch("kicad", 1500); }
void openKiCadPCBEditor() { launch("kicad", 1500); }
void openKiCadSymbolEditor() { launch("kicad", 1500); }
void openKiCadFootprintEditor() { launch("kicad", 1500); }
void openKiCadCalculatorTools() { launch("pcb_calculator", 1500); }
void openKiCadGerberViewer() { launch("gerbview", 1500); }
void openKiCadImageConverter() { launch("bitmap2component", 1500); }
void openKiCadDrawingSheetEditor() { launch("pl_editor", 1500); }
void openKiCadPluginandContentManager() { launch("kicad", 1500); }

// Slack Functions
void openSlackHome() { launch("slack", 1500); }
void openSlackActivity() { launch("slack", 1500); Keyboard.press(KEY_LEFT_CTRL); Keyboard.press(KEY_LEFT_SHIFT); Keyboard.press('a'); delay(200); Keyboard.releaseAll(); }
void openSlackDMs() { launch("slack", 1500); Keyboard.press(KEY_LEFT_CTRL); Keyboard.press(KEY_LEFT_SHIFT); Keyboard.press('k'); delay(200); Keyboard.releaseAll(); }
void openSlackToDos() { launch("slack", 1500); }
void openSlackFiles() { launch("slack", 1500); }

// FreeCAD Functions
void openFreeCAD() { launch("freecad", 1500); }
void openFreeCADParametricBody() { launch("freecad", 5000); Keyboard.press(KEY_LEFT_CTRL); Keyboard.press('n'); delay(200); Keyboard.releaseAll(); }
void openFreeCADAssembly() { launch("freecad", 5000); }
void openFreeCADBIM() { launch("freecad", 5000); }
void openFreeCAD2dDraft() { launch("freecad", 5000); }
void openFreeCADOpenFile() { Keyboard.press(KEY_LEFT_CTRL); Keyboard.press('o'); delay(200); Keyboard.releaseAll(); }
void openFreeCADEmptyFile() { Keyboard.press(KEY_LEFT_CTRL); Keyboard.press('n'); delay(200); Keyboard.releaseAll(); }

// Browser Functions
void openBrowser() { media(MEDIA_WWW_SEARCH); }
void openBrowserGoogle() { media(MEDIA_WWW_SEARCH); delay(1000); Keyboard.println("https://www.google.com"); }
void openBrowserYoutube() { media(MEDIA_WWW_SEARCH); delay(1000); Keyboard.println("https://www.youtube.com"); }
void openBrowserGMail() { media(MEDIA_WWW_SEARCH); delay(1000); Keyboard.println("https://mail.google.com/mail/u/0/#inbox"); }

// OBS Functions
void openOBS() { launch("obs", 1500); }
void openOBS_1() { Keyboard.press(KEY_LEFT_CTRL); Keyboard.press(KEY_LEFT_SHIFT); Keyboard.press('1'); delay(200); Keyboard.releaseAll(); }
void openOBS_2() { Keyboard.press(KEY_LEFT_CTRL); Keyboard.press(KEY_LEFT_SHIFT); Keyboard.press('2'); delay(200); Keyboard.releaseAll(); }

// Generated by addCode.py, b1-b10 buttons, b11 rotary CCW, b12 rotary CW, b13 rotary button
// BEGIN BUTTONS
void b1() { openSlackHome(); }
void b2() { openKiCadSchematicEditor(); }
void b3() { openKiCadPCBEditor(); }
void b4() { openFreeCADAssembly(); }
void b5() { openFreeCADBIM(); }
void b6() { openBrowserYoutube(); }
void b7() { openBrowserGMail(); }
void b8() { openOBS_1(); }
void b9() { media(MEDIA_VOLUME_UP); }
void b10() { media(MEDIA_MUTE); }
void b11() { media(MEDIA_VOLUME_UP); }
void b12() { media(MEDIA_VOLUME_DOWN); }
void b13() { media(MEDIA_MUTE); }
// END BUTTONS

void (*b[])() = {b1, b2, b3, b4, b5, b6, b7, b8, b9, b10};

void readButtons() {
    for (int i = 0; i < numberOfButtons; i++) { if (detectButtonPress(buttons[i])) { b[i](); } }
}
