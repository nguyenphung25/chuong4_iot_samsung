# Slides 72 & 74 – DHT11 temperature visualization (current CircuitPython driver)
# Install: adafruit-blinka and adafruit-circuitpython-dht
from matplotlib import animation
from matplotlib import pyplot as plt
import numpy as np
import board
import adafruit_dht

sensor = adafruit_dht.DHT11(board.D20)

fig = plt.figure()
ax = plt.axes(xlim=(0, 30), ylim=(15, 45))
max_points = 30
line, = ax.plot(
    np.arange(max_points),
    np.full(max_points, np.nan, dtype=float),
    lw=1,
    color="blue",
    marker="d",
    ms=2,
)
ax.set_title("DHT11 Temperature")
ax.set_xlabel("Sample")
ax.set_ylabel("Temperature (°C)")


def init():
    return (line,)


def animate(_):
    try:
        temperature = sensor.temperature
    except RuntimeError:
        # DHT sensors occasionally return a transient read error.
        return (line,)

    if temperature is not None:
        old_y = line.get_ydata()
        new_y = np.r_[old_y[1:], temperature]
        line.set_ydata(new_y)
    return (line,)


anim = animation.FuncAnimation(
    fig,
    animate,
    init_func=init,
    frames=200,
    interval=2000,
    blit=False,
    cache_frame_data=False,
)

try:
    plt.show()
finally:
    sensor.exit()
