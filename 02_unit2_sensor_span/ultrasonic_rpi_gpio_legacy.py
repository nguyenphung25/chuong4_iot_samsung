# Slide 49 – Raw RPi.GPIO HC-SR04 example (legacy/reference)
# Slide 49 uses BCM GPIO17=TRIG and BCM GPIO18=ECHO.
import time
import RPi.GPIO as GPIO

TRIG = 17
ECHO = 18

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

try:
    while True:
        GPIO.output(TRIG, False)
        time.sleep(0.5)

        GPIO.output(TRIG, True)
        time.sleep(0.00001)
        GPIO.output(TRIG, False)

        while GPIO.input(ECHO) == 0:
            start = time.time()

        while GPIO.input(ECHO) == 1:
            stop = time.time()

        time_interval = stop - start
        distance = round(time_interval * 17000, 2)
        print(f"distance : {distance}")
except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()
