#include "mapping.h"

const int clk = 36, dt = 39, bt = 34;
int counter = 50, prevStateCLK, currStateCLK; // Rotary encoder variables
const int rgb = 12;

String encdir = "";

void setup() {
    Serial.begin(115200);

    for (int i = 0; i < numberOfButtons; i++) { pinMode(buttons[i], INPUT_PULLUP); }

    pinMode(clk, INPUT);
    pinMode(dt, INPUT);
    pinMode(bt, INPUT);

    prevStateCLK = digitalRead(clk);

    Keyboard.begin();

    #if USE_USB
        Consumer.begin();
        USB.begin();
    #endif
}

void loop() {
    #if USE_USB
        readButtons();
        readRotary();
    #else
        if (Keyboard.isConnected()) {
            readButtons();
            readRotary();
        }
    #endif
}

// Extra Functions
void readRotary() {
    currStateCLK = digitalRead(clk);

    if (currStateCLK != prevStateCLK) {
        if (digitalRead(dt) != currStateCLK) {
            counter--;
            encdir = "CCW";
            b11();
        } else {
            counter++;
            encdir = "CW";
            b12();
        }

        Serial.print("Direction: ");
        Serial.print(encdir);
        Serial.print(" -- Value: ");
        Serial.println(counter);
    }

    if (detectButtonPress(bt)) b13();

    prevStateCLK = currStateCLK;
}
