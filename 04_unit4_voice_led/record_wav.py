# Slide 86 – Record audio from USB microphone and save input.wav
import sounddevice as sd
import wavio

SAMPLE_RATE = 16000
DURATION_SEC = 2
FILENAME = "input.wav"


def record_to_wav():
    print(f"Recording {DURATION_SEC} seconds... Speak now.")
    audio = sd.rec(
        int(DURATION_SEC * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
    )
    sd.wait()

    wavio.write(FILENAME, audio, SAMPLE_RATE, sampwidth=2)
    print(f"Saved recording to {FILENAME}")


if __name__ == "__main__":
    record_to_wav()
