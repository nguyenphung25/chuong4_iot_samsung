# Slides 72 & 74 – Legacy code style shown in the slide
# This requires the older Adafruit_DHT package and may not work on a current Pi OS/Python release.
from matplotlib import pyplot as plt
from matplotlib import animation
import numpy as np
import Adafruit_DHT

sensor = Adafruit_DHT.DHT11
pin = 20

fig = plt.figure()
ax = plt.axes(xlim=(0, 30), ylim=(15, 45))
max_points = 30
line, = ax.plot(
    np.arange(max_points),
    np.ones(max_points, dtype=float) * np.nan,
    lw=1,
    color="blue",
    marker="d",
    ms=2,
)


def init():
    return line,


def animate(_):
    _humidity, temperature = Adafruit_DHT.read_retry(sensor, pin)
    if temperature is None:
        return line,

    old_y = line.get_ydata()
    new_y = np.r_[old_y[1:], temperature]
    line.set_ydata(new_y)
    return line,


anim = animation.FuncAnimation(
    fig,
    animate,
    init_func=init,
    frames=200,
    interval=2000,
    blit=False,
    cache_frame_data=False,
)
plt.show()
