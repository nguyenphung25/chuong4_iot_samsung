# Slide 19 – psutil CPU example
import psutil

print(psutil.cpu_percent(interval=1))
print(psutil.cpu_count())
