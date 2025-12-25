int ldrPin = 2;
int red = 3;
int green = 4;

void setup() {
  Serial.begin(9600);
  pinMode(ldrPin, INPUT);
  pinMode(green, OUTPUT);
  pinMode(red, OUTPUT);
}

void loop() {
  int value = digitalRead(ldrPin); // HIGH or LOW
  Serial.println(value);

  if (value == HIGH) { // THIEF
    Serial.println("THIEF");

    digitalWrite(green, LOW);   // green OFF

    // red BLINK (toggle)
    digitalWrite(red, HIGH);
    delay(150);
    digitalWrite(red, LOW);
    delay(150);

  } else { // SAFE
    Serial.println("SAFE");

    digitalWrite(green, HIGH);  // green ON
    digitalWrite(red, LOW);     // red OFF (must be forced OFF)
    delay(200);                 // keep safe stable
  }
}
