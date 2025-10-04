#Step1a: Setup Text to Speech–TTS–model with gTTS
import os
from gtts import gTTS
def text_to_speech_with_gtts_old(input_text, output_filepath):
    language="en"

    audioobj= gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)

input_text = "Hello! This is a test using ElevenLabs text to speech version 2."
#text_to_speech_with_gtts_old(input_text=input_text, output_filepath="gtts_testing.mp3")

#Step1b: Setup Text to Speech–TTS–model with ElevenLabs
import elevenlabs
from elevenlabs.client import ElevenLabs

ELEVENLABS_API_KEY=os.environ.get("ELEVENLABS_API_KEY")

def text_to_speech_with_elevenlabs_old(input_text, output_filepath):
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

    # Stream audio in chunks
    with open(output_filepath, "wb") as f:
        for chunk in client.text_to_speech.convert(
            voice_id="CwhRBWXzGAHq8TQ4Fs17",   # Default Rachel voice
            model_id="eleven_turbo_v2",
            text=input_text
        ):
            f.write(chunk)

text_to_speech_with_elevenlabs_old(input_text, output_filepath="elevenlabs_testing.mp3")

