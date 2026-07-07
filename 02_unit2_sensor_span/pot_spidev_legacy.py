# Slide 43 – Raw SPI example for MCP3008 (legacy/reference)
import time
import spidev

spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 1_000_000


def ReadVol(vol: int) -> int:
    adc = spi.xfer2([1, (8 + vol) << 4, 0])
    data = ((adc[1] & 3) << 8) + adc[2]
    return data


mcp3008 = 0

try:
    while True:
        a_1 = ReadVol(mcp3008)
        print("readvol : ", a_1, "Voltage:", 3.3 * a_1 / 1024)
        time.sleep(0.5)
except KeyboardInterrupt:
    pass
finally:
    spi.close()
