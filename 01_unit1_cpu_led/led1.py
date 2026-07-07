# Slide 9 – Turn on LED
# GPIO Zero uses BCM GPIO numbering.
from signal import pause
from gpiozero import LED

led_red = LED(20)

try:
    led_red.on()
    print("LED is ON. Press Ctrl+C to stop.")
    pause()
except KeyboardInterrupt:
    pass
finally:
    led_red.off()
    led_red.close()
