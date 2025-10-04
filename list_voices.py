import os
from elevenlabs.client import ElevenLabs


ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

voices = client.voices.get_all()

for v in voices.voices:
    print(f"Name: {v.name}, ID: {v.voice_id}")

'''
Name: Roger, ID: CwhRBWXzGAHq8TQ4Fs17
Name: Sarah, ID: EXAVITQu4vr4xnSDxMaL
Name: Laura, ID: FGY2WhTYpPnrIDTdsKH5
Name: Charlie, ID: IKne3meq5aSn9XLyUdCD
Name: George, ID: JBFqnCBsd6RMkjVDRZzb
Name: Callum, ID: N2lVS1w4EtoT3dr4eOWO
Name: River, ID: SAz9YHcvj6GT2YYXdXww
Name: Liam, ID: TX3LPaxmHKxFdv7VOQHJ
Name: Alice, ID: Xb7hH8MSUJpSbSDYk0k2
Name: Matilda, ID: XrExE9yKIg1WjnnlVkGX
Name: Will, ID: bIHbv24MWmeRgasZH58o
Name: Jessica, ID: cgSgspJ2msm6clMCkdW9
Name: Eric, ID: cjVigY5qzO86Huf0OWal
Name: Chris, ID: iP95p4xoKVk53GoZ742B
Name: Brian, ID: nPczCjzI2devNBz1zQrb
Name: Daniel, ID: onwK4e9ZLuTAKqWW03F9
Name: Lily, ID: pFZP5JQG7iQjIQuC4Bku
Name: Bill, ID: pqHfZKP75CvOlQylNhV4

'''