# Slide 21 – psutil disk example
import psutil

print(psutil.disk_partitions())
print(psutil.disk_usage("/"))
