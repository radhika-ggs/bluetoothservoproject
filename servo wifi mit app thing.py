def servocontrol(info):
    print("Servo Control executing")
    print(info)
    direction = 1
    speed = 0.1  # default speed
    if "S" in info:
        speed = float(info.get("S"))

    direction = (info.get("D"))
    angle = int(info.get("A"))

    if direction == 1:  #1 HERE MEANS CLOCKWISE, 0 MEANS ANTI-CLOCKWISE
        # clockwise
        for angle in range(0, angle):
            Myservo.write_angle(A)
            time.sleep(speed)

        for A in range(angle, -1, -1):
            Myservo.write_angle(A)
            time.sleep(speed)

    elif direction == 0:  #1 HERE MEANS CLOCKWISE, 0 MEANS ANTI-CLOCKWISE
        # anticlockwise
        for angle in range(angle, -1, -1):
            Myservo.write_angle(A)
            time.sleep(speed)

        for A in range(0, angle):
            Myservo.write_angle(A)
            time.sleep(speed)
#____________________________________________

#____________________________________________
from servo import Servo
#we have to install a library to esp32 - (ONE TIME PER ESP32) - https://github.com/pvanallen/esp32-getstarted/blob/master/examples/servo.py
import time
#INCLUDE LIBRARIES
from machine import Pin

from applink import AppInventorLink

#INITIALIZE PIN AS OUTPUT
#SERVO AS AN OUTPUT DEVICE
servo_pin=Pin(19,Pin.OUT)
Myservo = Servo(servo_pin)
#INITIALIZE SERVO
app = AppInventorLink()
# Start ESP32 in Access Point (Hotspot) mode
# The phone will connect to this Wi-Fi network
app.start_ap("Radishwifi", "12345678") #name = Radishwifi password = 132
app.on_request(servocontrol) #basically says that the function ledControl will only work when the app requests it
# Link the function so the library knows what to run
#app.on_request(handle_app_request)

# Main Loop
while True:
    app.process()
    time.sleep_ms(50)
    
    
