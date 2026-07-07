# Slide 15 – Control three LEDs sequentially
from time import sleep
from gpiozero import LED

led = {
    "red": LED(5),
    "yellow": LED(6),
    "green": LED(13),
}

try:
    while True:
        for color, device in led.items():
            print(f"Blinking {color}")
            device.on()
            sleep(1)
            device.off()
            sleep(1)
except KeyboardInterrupt:
    pass
finally:
    for device in led.values():
        device.off()
        device.close()
