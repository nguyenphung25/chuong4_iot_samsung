# Slides 101–104 – input.wav → STT → LED control
from time import sleep

from gpiozero import LED
from openai import OpenAI

client = OpenAI()
led = LED(20)


def audio_to_text(filename: str = "input.wav") -> str:
    with open(filename, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model="gpt-4o-transcribe",
            file=audio_file,
            response_format="text",
            prompt="The user will speak English commands such as 'turn on', 'turn off', or 'blink'.",
        )

    text = getattr(transcription, "text", str(transcription))
    return text.strip().lower()


def handle_command(text: str) -> None:
    print("Recognized text:", text)

    if "turn off" in text:
        print("Command: TURN OFF -> LED OFF")
        led.off()
    elif "turn on" in text:
        print("Command: TURN ON -> LED ON for 5 seconds")
        led.on()
        sleep(5)
        led.off()
    elif "blink" in text:
        print("Command: BLINK -> LED blink 3 times")
        for _ in range(3):
            led.on()
            sleep(0.5)
            led.off()
            sleep(0.5)
    else:
        print("Unknown command. No LED action.")


if __name__ == "__main__":
    try:
        command_text = audio_to_text("input.wav")
        handle_command(command_text)
    finally:
        led.off()
        led.close()
