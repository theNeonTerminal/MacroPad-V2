const int8_t buttons[10] = {15,16,17,18,19,21,22,23,4,5};
const int clk = 36, dt = 39, bt = 34; int counter = 0, prevStateCLK, currStateCLK; // rotary encoder variables
const int rgb = 12;
String encdir = "";

void setup(){
  Serial.begin(115200);
  for (int i = 0; i < 10; i++){
    pinMode(buttons[i], INPUT_PULLUP);
  };
  pinMode(clk, INPUT);
  pinMode(dt, INPUT);
  pinMode(bt, INPUT);

  prevStateCLK = digitalRead(clk);
}
void loop(){
  readRotoary();
  if (!(digitalRead(bt))) Serial.println("press");
  delay(100);
}

// Extra Functions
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
void readRotoary() {
  currStateCLK = digitalRead(clk);

  if (currStateCLK != prevStateCLK) {
    if (digitalRead(dt) != currStateCLK) {
      counter--;
      encdir = "CCW";
    } else {
      counter++;
      encdir = "CW";
    }

    Serial.print("Direction: ");
    Serial.print(encdir);
    Serial.print(" -- Value: ");
    Serial.println(counter);
  }
  prevStateCLK = currStateCLK;
}
