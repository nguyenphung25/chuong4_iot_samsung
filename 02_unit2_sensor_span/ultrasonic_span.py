# Slides 55–56 – Log distance only when it is within the potentiometer span
from datetime import datetime
from pathlib import Path
from time import sleep

from gpiozero import DistanceSensor, MCP3008

pot = MCP3008(7)
ultrasonic = DistanceSensor(echo=21, trigger=20)
log_file = Path(__file__).with_name("distance_log.txt")

try:
    with log_file.open("w", encoding="utf-8") as file:
        while True:
            dist = ultrasonic.distance * 100
            span = pot.value * 100
            dist, span = round(dist, 3), round(span, 3)

            if dist <= span:
                print(f"scaled span : {span}, dist : {dist}")
                timestamp = datetime.now().strftime("%Y/%m/%d %H:%M:%S")
                data = f"{timestamp} -> distance : {dist}, span : {span}\n"
                file.write(data)
                file.flush()
            else:
                print(f"Distance > span!! scaled span : {span}, dist : {dist}")

            sleep(1)
except KeyboardInterrupt:
    print("\nStopped by user.")
finally:
    pot.close()
    ultrasonic.close()
