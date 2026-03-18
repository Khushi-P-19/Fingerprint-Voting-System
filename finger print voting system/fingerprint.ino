#include <Adafruit_Fingerprint.h>
#include <SoftwareSerial.h>

// Define the fingerprint sensor serial pins
SoftwareSerial mySerial(4, 5); // RX, TX

Adafruit_Fingerprint finger = Adafruit_Fingerprint(&mySerial);

void setup() {
  Serial.begin(9600);            // Start the serial communication with the PC
  finger.begin(57600);            // Start communication with the fingerprint sensor

  if (finger.verifyPassword()) {
    Serial.println("Found fingerprint sensor!");
  } else {
    Serial.println("Did not find fingerprint sensor :(");
    while (1);  // halt the program if sensor is not found
  }
}

uint8_t id = 1; // You can change this ID for each new fingerprint

void loop() {
  Serial.println("Ready to enroll a new fingerprint.");
  enrollFinger(id);
  id++;
  delay(2000); // Wait 2 seconds before next enrollment
}

uint8_t enrollFinger(uint8_t id) {
  int p = -1;
  Serial.print("Enrolling ID #"); Serial.println(id);

  while (p != FINGERPRINT_OK) {
    p = finger.getImage();
    switch (p) {
      case FINGERPRINT_OK:
        Serial.println("Image taken");
        break;
      case FINGERPRINT_NOFINGER:
        Serial.println("No finger detected, place finger again");
        break;
      case FINGERPRINT_IMAGEFAIL:
        Serial.println("Imaging error");
        return p;
      default:
        Serial.println("Unknown error");
        return p;
    }
  }

  // Convert the image to a template
  p = finger.image2Tz(1);
  switch (p) {
    case FINGERPRINT_OK:
      Serial.println("Image converted");
      break;
    case FINGERPRINT_IMAGEMESS:
      Serial.println("Image too messy");
      return p;
    default:
      Serial.println("Unknown error");
      return p;
  }

  // Create a model
  Serial.println("Remove finger and place it again");
  delay(2000);

  p = -1;
  while (p != FINGERPRINT_OK) {
    p = finger.getImage();
  }
  p = finger.image2Tz(2);

  p = finger.createModel();
  if (p == FINGERPRINT_OK) {
    Serial.println("Fingerprint created successfully");
  } else {
    Serial.println("Could not create fingerprint model");
    return p;
  }

  // Store the model in the sensor memory
  p = finger.storeModel(id);
  if (p == FINGERPRINT_OK) {
    Serial.println("Stored fingerprint successfully");
  } else {
    Serial.println("Could not store fingerprint model");
    return p;
  }

  return true;
}
