// ESP32 Bot Patroller (Line Follower proxy for camera)
// Uses IR Sensors to follow a line, serving as a patrol vehicle.

#define ENA 14
#define IN1 27
#define IN2 26
#define IN3 25
#define IN4 33
#define ENB 32

// IR Sensors for line following
#define IR_LEFT  35
#define IR_RIGHT 34

void setup() {
  Serial.begin(115200);
  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  pinMode(ENB, OUTPUT);
  
  pinMode(IR_LEFT, INPUT);
  pinMode(IR_RIGHT, INPUT);
}

void moveForward() {
  analogWrite(ENA, 150);
  analogWrite(ENB, 150);
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
}

void turnRight() {
  analogWrite(ENA, 150);
  analogWrite(ENB, 100);
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);
}

void turnLeft() {
  analogWrite(ENA, 100);
  analogWrite(ENB, 150);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
}

void stopBot() {
  analogWrite(ENA, 0);
  analogWrite(ENB, 0);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void loop() {
  int leftVal = digitalRead(IR_LEFT);
  int rightVal = digitalRead(IR_RIGHT);

  // Simple Line Follow Logic
  // Assuming HIGH means black line
  if(leftVal == HIGH && rightVal == HIGH) {
    moveForward();
  } else if (leftVal == LOW && rightVal == HIGH) {
    turnRight(); // Line is on the right
  } else if (leftVal == HIGH && rightVal == LOW) {
    turnLeft();  // Line is on the left
  } else {
    stopBot(); // Stop if lost line
  }

  delay(50);
}
