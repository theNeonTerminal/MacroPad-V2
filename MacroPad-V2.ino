#define USE_USB 0

#if USE_USB
  #include "USB.h"
  #include "USBHIDKeyboard.h"

  USBHIDKeyboard Keyboard;
#else
  #include <BleKeyboard.h>

  BleKeyboard Keyboard("MacroPAD V2", "theNeonTerminal", 0);
#endif

const int clk = 36, dt = 39, bt = 34, numberOfButtons = 10;
int counter = 50, prevStateCLK, currStateCLK; // Rotary encoder variables

const int8_t buttons[numberOfButtons] = {15, 16, 17, 18, 19, 21, 22, 23, 4, 5};
const int rgb = 12;

String encdir = "";

void setup() {
    Serial.begin(115200);

    for (int i = 0; i < numberOfButtons; i++) {
        pinMode(buttons[i], INPUT_PULLUP);
    }

    pinMode(clk, INPUT);
    pinMode(dt, INPUT);
    pinMode(bt, INPUT);

    prevStateCLK = digitalRead(clk);

    #if USE_USB
        USB.begin();
    #endif

    Keyboard.begin();
}

void loop() {
    #if USE_USB
        readButtons();
    #else
        if (Keyboard.isConnected()) {
            readButtons();
        }
    #endif
}

// Extra Functions

bool detectButtonPress(uint8_t pin) {
    // Simple function to detect keystrokes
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

void readRotoary() {
    currStateCLK = digitalRead(clk);

    if (currStateCLK != prevStateCLK) {
        if (digitalRead(dt) != currStateCLK) {
            counter--;
            encdir = "CCW";
            rotCCW();
        } else {
            counter++;
            encdir = "CW";
            rotCW();
        }

        Serial.print("Direction: ");
        Serial.print(encdir);
        Serial.print(" -- Value: ");
        Serial.println(counter);
    }

    prevStateCLK = currStateCLK;
}

// To be modified by Python later on

// Rotary Encoder Functions

void rotCW() {
    Serial.println("Rotary CW");
    Keyboard.write(KEY_MEDIA_VOLUME_UP);
}

void rotCCW() {
    Serial.println("Rotary CCW");
    Keyboard.write(KEY_MEDIA_VOLUME_DOWN);
}

void rotButton() {}

// Button Functions

void b1()  { Serial.println("Button 1"); }
void b2()  { Serial.println("Button 2"); }
void b3()  { Serial.println("Button 3"); }
void b4()  { Serial.println("Button 4"); }
void b5()  { Serial.println("Button 5"); }
void b6()  { Serial.println("Button 6"); }
void b7()  { Serial.println("Button 7"); }
void b8()  { Serial.println("Button 8"); }
void b9()  { Serial.println("Button 9"); }
void b10() { Serial.println("Button 10"); }

void (*b[])() = {b1, b2, b3, b4, b5, b6, b7, b8, b9, b10};

void readButtons() {
    for (int i = 0; i < numberOfButtons; i++) {
        if (detectButtonPress(buttons[i])) {
            b[i]();
        }
    }

    readRotoary();
}
