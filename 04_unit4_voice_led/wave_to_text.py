# Slide 93 – Convert WAV/MP3 audio to text with OpenAI Speech-to-Text
from openai import OpenAI

client = OpenAI()


def audio_to_text(filename: str = "input.wav") -> str:
    with open(filename, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model="gpt-4o-transcribe",
            file=audio_file,
            response_format="text",
            prompt="The user will speak English commands such as 'turn on', 'turn off', or 'blink'.",
        )

    text = getattr(transcription, "text", str(transcription))
    return text.strip()


if __name__ == "__main__":
    text = audio_to_text("input.wav")
    print("Recognized text:", text)
