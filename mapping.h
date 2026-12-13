#pragma once
#include <Arduino.h>
#include <memory>
#include <ratio>

#define USE_USB 0
char OS[10] = "Linux";

#if USE_USB
  #include "USB.h"
  #include "USBHIDKeyboard.h"

  USBHIDKeyboard Keyboard;
#else
  #include <BleKeyboard.h>

  BleKeyboard Keyboard("MacroPAD V2", "theNeonTerminal", 0);
#endif

// Rotary Encoder Functions
void rotCW() { Serial.println("Rotary CW"); Keyboard.write(KEY_MEDIA_VOLUME_UP); }
void rotCCW() { Serial.println("Rotary CCW"); Keyboard.write(KEY_MEDIA_VOLUME_DOWN); }
void b0() {}

// Button Functions
void b1() { openSlackHome(); }
void b2() { openKiCadSchematicEditor(); }
void b3() { openFreeCADParametricBody(); }
void b4() { openBroswerGoogle(); }
void b5() { openBroswerGoogle(); }
void b6() { openBroswerGMail(); }
void b7() { Keyboard.write(KEY_MEDIA_MUTE); }
void b8() { Keyboard.write(KEY_MEDIA_VOLUME_UP); }
void b9() { Keyboard.write(KEY_MEDIA_VOLUME_DOWN); }
void b10() { openOBS_2(); }

void (*b[])() = {b1, b2, b3, b4, b5, b6, b7, b8, b9, b10};

void readButtons() {
    for (int i = 0; i < numberOfButtons; i++) { if (detectButtonPress(buttons[i])) { b[i](); } }
    readRotary();
}

// Predefined Fundctions
void openMenuLinux(){Keyboard.press(KEY_LEFT_GUI); Keyboard.press(KEY_HOME); delay(1000);}
void openMenuMac(){Keyboard.press(KEY_LEFT_GUI); Keyboard.press(KEY_HOME); delay(1000);}
void openMenuWindows(){Keyboard.press(KEY_LEFT_GUI); delay(1000);}
void checkOS () {if (strcmp(OS, "Linux") == 0) openMenuLinux(); else if (strcmp(OS, "Windows") == 0) openMenuWindows(); else if (strcmp(OS, "Mac") == 0) openMenuMac();}

void openKiCad() {checkOS(); Keyboard.print("Kicad"); Keyboard.press(KEY_END); Keyboard.releaseAll();}
void openKiCadSchematicEditor() {checkOS(); Keyboard.releaseAll();}
void openKiCadPCBEditor() {checkOS(); Keyboard.releaseAll();}
void openKiCadSymbolEditor() {checkOS(); Keyboard.releaseAll();}
void openKicadFootprintEditor() {checkOS(); Keyboard.releaseAll();}
void openKiCadCaclulatorTools() {checkOS(); Keyboard.releaseAll();}
void openKiCadGerberViewer() {checkOS(); Keyboard.releaseAll();}
void openKiCadImageConverter() {checkOS(); Keyboard.releaseAll();}
void openKiCadPlugins() {checkOS(); Keyboard.releaseAll();}

void openSlackHome() {checkOS(); Keyboard.print("slack"); Keyboard.press(KEY_END); Keyboard.releaseAll();}
void openSlackActivity() {}
void openSlackDMs() {}
void openSlackToDos() {}
void openSlackFiles () {}

void openFreeCAD() {checkOS(); Keyboard.print("Freecad"); Keyboard.press(KEY_END); Keyboard.releaseAll();}
void openFreeCADParametricBody() {}
void openFreeCADAssembly() {}
void openFreeCADBIM() {}
void openFreeCAD2dDraft() {}
void openFreeCADOpenFile() {}
void openFreeCADEmptyFile() {}

void openBrowser() {checkOS(); Keyboard.print("chrome"); Keyboard.press(KEY_END); Keyboard.releaseAll();}
void openBrowserGoogle() {Keyboard.press(KEY_LEFT_GUI); Keyboard.press('b'); Keyboard.releaseAll(); delay(1000); Keyboard.println("https://www.google.com");}
void openBrowserYoutube() {Keyboard.press(KEY_LEFT_GUI); Keyboard.press('b'); Keyboard.releaseAll(); delay(1000); Keyboard.println("https://www.youtube.com");}
void openBrowserGMAIL() {Keyboard.press(KEY_LEFT_GUI); Keyboard.press('b'); Keyboard.releaseAll(); delay(1000); Keyboard.println("https://mail.google.com/mail/u/0/#inbox");}

void openOBS() {checkOS(); Keyboard.print("obs studio"); Keyboard.press(KEY_END); }
void openOBS_1() {}
void openOBS_2() {}

