# Slide 114 – Exercise solution: voice control with three LEDs
# Red GPIO5, yellow GPIO6, green GPIO13 (BCM numbering)
import io
from time import sleep
import wave

from gpiozero import LED
import numpy as np
from openai import OpenAI
import sounddevice as sd

client = OpenAI()
leds = {
    "red": LED(5),
    "yellow": LED(6),
    "green": LED(13),
}


def all_off() -> None:
    for device in leds.values():
        device.off()


def record_audio(duration: float = 2.0, fs: int = 16000):
    print("Say your command within 2 seconds...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
    sd.wait()
    return fs, audio


def audio_to_text_from_memory(fs: int, audio) -> str:
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(fs)
        wav_file.writeframes(audio.astype(np.int16).tobytes())

    buffer.seek(0)
    transcription = client.audio.transcriptions.create(
        model="gpt-4o-transcribe",
        file=("input.wav", buffer, "audio/wav"),
        response_format="text",
        prompt=(
            "The user will speak one of these English LED commands: "
            "turn on, turn off, red, yellow, green."
        ),
    )
    text = getattr(transcription, "text", str(transcription))
    return text.strip().lower()


def handle_command(text: str) -> None:
    print("Recognized text:", text)

    if "turn off" in text:
        all_off()
    elif "turn on" in text or "turn-on" in text:
        for device in leds.values():
            device.on()
    elif "red" in text:
        all_off()
        leds["red"].on()
    elif "yellow" in text:
        all_off()
        leds["yellow"].on()
    elif "green" in text:
        all_off()
        leds["green"].on()
    else:
        print("Unknown command. No LED action.")


if __name__ == "__main__":
    try:
        fs, audio = record_audio()
        handle_command(audio_to_text_from_memory(fs, audio))
        sleep(5)
    finally:
        all_off()
        for device in leds.values():
            device.close()
