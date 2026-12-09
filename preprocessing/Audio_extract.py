import wave

# Edit these values
INPUT_WAV = r"C:\Users\PRITHVIKIRAN\Desktop\nova-video-inference\data\audio_only_both_participants.wav"
OUTPUT_WAV = r"C:\Users\PRITHVIKIRAN\Desktop\nova-video-inference\data\audio_clip.wav"
START_SECONDS = 1
END_SECONDS = 10

if END_SECONDS <= START_SECONDS:
    raise ValueError("End time must be after start time")

with wave.open(INPUT_WAV, "rb") as source:
    rate = source.getframerate()
    first = round(START_SECONDS * rate)
    last = round(END_SECONDS * rate)

    if last > source.getnframes():
        raise ValueError("End time exceeds the recording length")

    source.setpos(first)
    audio = source.readframes(last - first)

    with wave.open(OUTPUT_WAV, "wb") as clip:
        clip.setnchannels(source.getnchannels())
        clip.setsampwidth(source.getsampwidth())
        clip.setframerate(rate)
        clip.writeframes(audio)