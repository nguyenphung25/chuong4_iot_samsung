# Slide 50 – Read HC-SR04 distance via GPIO Zero
# BCM GPIO21: ECHO, BCM GPIO20: TRIG
from time import sleep
from gpiozero import DistanceSensor

ultrasonic = DistanceSensor(echo=21, trigger=20)

try:
    while True:
        print(round(ultrasonic.distance * 100, 3))
        sleep(0.5)
except KeyboardInterrupt:
    pass
finally:
    ultrasonic.close()
