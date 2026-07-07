# Slide 12 – Control LED with input string
from gpiozero import LED

led_red = LED(20)

try:
    while True:
        command = input("Command [on/off/exit]: ").strip().lower()

        if command == "on":
            led_red.on()
            print("LED ON")
        elif command == "off":
            led_red.off()
            print("LED OFF")
        elif command in {"exit", "quit"}:
            break
        else:
            print("invalid command")
except KeyboardInterrupt:
    pass
finally:
    led_red.off()
    led_red.close()
