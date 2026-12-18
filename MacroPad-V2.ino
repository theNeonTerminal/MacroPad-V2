#include "mapping.h"
#include <Adafruit_NeoPixel.h>

const int clk = 36, dt = 39, bt = 34;
int counter = 50, prevStateCLK, currStateCLK; // Rotary encoder variables
const int rgb = 12;
Adafruit_NeoPixel strip(16, rgb, NEO_GRB+NEO_KHZ800)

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

    strip.begin();
    strip.setBrightness(100);
    strip.show();
}

void loop() {
    #if USE_USB
        readButtons();
        readRotary();
        RGBRainbow();
    #else
        if (Keyboard.isConnected()) {
            readButtons();
            RGBRainbow();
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
    delay(1);
}

void RGBRainbow(){
  static uint16_t hue = 0;
  for (int i = 0; i < 16; i++){
    uint16_t pixelHue = (hue+ (i*65536L/16)) & 0xFFFFFF;
    strip.setPixelColor(i, strip.gamma32(strip.stripColorHSV(pixelHue)));
  }
  strip.show();
  huse+=256;
}
