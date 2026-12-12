const float R = 220.0;   // resistor in ohms

void setup() {
  Serial.begin(9600);
}

void loop() {
  float vA0 = analogRead(A0) * 5.0 / 1023.0;  // before resistor
  float vA1 = analogRead(A1) * 5.0 / 1023.0;  // across LED
  float current_mA = (vA0 - vA1) / R * 1000.0;

  Serial.print(vA1, 3);
  Serial.print(",");
  Serial.println(current_mA, 3);
  delay(50);
}

