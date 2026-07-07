# Slides 35–36 – CPU monitoring project
from datetime import datetime
from pathlib import Path
from time import sleep

import psutil
from gpiozero import LED

led_yellow = LED(20)
led_red = LED(21)
log_file = Path(__file__).with_name("cpu_usage_log.txt")

try:
    with log_file.open("w", encoding="utf-8") as file:
        while True:
            cpu_usage = psutil.cpu_percent(interval=1, percpu=True)
            cpu_usage_mean = round(sum(cpu_usage) / len(cpu_usage), 3)
            print(f"CPU usage(%) : {cpu_usage_mean}%")

            if 30 < cpu_usage_mean < 60:
                led_yellow.on()
                led_red.off()
            elif cpu_usage_mean >= 60:
                led_yellow.on()
                led_red.on()
            else:
                led_yellow.off()
                led_red.off()

            timestamp = datetime.now().strftime("%Y/%m/%d %H:%M:%S")
            data = f"{timestamp} -> cpu usage(%) : {cpu_usage_mean}%\n"
            file.write(data)
            file.flush()
            sleep(1)
except KeyboardInterrupt:
    print("\nStopped by user.")
finally:
    led_yellow.off()
    led_red.off()
    led_yellow.close()
    led_red.close()
