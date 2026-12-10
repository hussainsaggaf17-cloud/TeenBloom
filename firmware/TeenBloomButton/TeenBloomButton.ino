const byte buttonPin = 2;
bool previous = HIGH;
bool stable = HIGH;
unsigned long changedAt = 0;

void setup() {
  pinMode(buttonPin, INPUT_PULLUP);
  Serial.begin(115200);
}

void loop() {
  bool sample = digitalRead(buttonPin);
  if (sample != previous) {
    previous = sample;
    changedAt = millis();
  }
  if (sample != stable && millis() - changedAt >= 30) {
    stable = sample;
    Serial.println(stable == LOW ? "PTT_DOWN" : "PTT_UP");
  }
}
