# Slides 108–113 – Microphone → in-memory WAV → STT → LED control
import io
from time import sleep
import wave

from gpiozero import LED
import numpy as np
from openai import OpenAI
import sounddevice as sd

client = OpenAI()
led = LED(20)


def record_audio(duration: float = 2.0, fs: int = 16000):
    print("Say your command within 2 seconds...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
    sd.wait()
    print("Recording finished.")
    return fs, audio


def audio_to_text_from_memory(fs: int, audio) -> str:
    pcm_data = audio.astype(np.int16).tobytes()
    buffer = io.BytesIO()

    with wave.open(buffer, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(fs)
        wav_file.writeframes(pcm_data)

    buffer.seek(0)
    transcription = client.audio.transcriptions.create(
        model="gpt-4o-transcribe",
        file=("input.wav", buffer, "audio/wav"),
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
        fs, audio = record_audio(duration=2.0, fs=16000)
        command_text = audio_to_text_from_memory(fs, audio)
        handle_command(command_text)
    finally:
        led.off()
        led.close()
