# Slide 10 – Blink LED
from signal import pause
from gpiozero import LED

led_red = LED(20)

try:
    led_red.blink(on_time=1, off_time=1)
    print("LED is blinking. Press Ctrl+C to stop.")
    pause()
except KeyboardInterrupt:
    pass
finally:
    led_red.off()
    led_red.close()
