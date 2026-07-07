# Slide 44 – Read potentiometer value via GPIO Zero + MCP3008
from time import sleep
from gpiozero import MCP3008

pot = MCP3008(7)

try:
    while True:
        print(pot.value * 100)
        sleep(1)
except KeyboardInterrupt:
    pass
finally:
    pot.close()
