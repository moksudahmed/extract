import ffmpeg
from pydub import AudioSegment, silence
import os

def extract_audio(video_path, output_audio_path="raw_audio.wav"):
    """
    Extracts audio from video and saves as .wav.
    """
    ffmpeg.input(video_path).output(output_audio_path).run(overwrite_output=True)
    print(f"✅ Extracted audio to: {output_audio_path}")
    return output_audio_path

def remove_silence(input_audio_path, output_trimmed_path="trimmed_audio.wav", silence_thresh=-40, min_silence_len=1000):
    """
    Removes silence from .wav audio.
    """
    print("🔍 Loading audio...")
    audio = AudioSegment.from_file(input_audio_path, format="wav")

    print("🔍 Detecting non-silent chunks...")
    chunks = silence.split_on_silence(
        audio,
        min_silence_len=min_silence_len,
        silence_thresh=silence_thresh,
        keep_silence=200
    )

    if not chunks:
        print("⚠️ No non-silent parts detected.")
        return None

    print(f"🧩 Found {len(chunks)} non-silent chunks.")
    cleaned_audio = AudioSegment.empty()
    for chunk in chunks:
        cleaned_audio += chunk

    cleaned_audio.export(output_trimmed_path, format="wav")
    print(f"✅ Trimmed audio saved to: {output_trimmed_path}")
    return output_trimmed_path

def convert_wav_to_mp3(input_wav_path, output_mp3_path):
    """
    Converts a .wav file to .mp3 format.
    """
    audio = AudioSegment.from_wav(input_wav_path)
    audio.export(output_mp3_path, format="mp3")
    print(f"✅ Converted to MP3: {output_mp3_path}")
    return output_mp3_path

# --------- Usage ---------

video_file = "D:/Development/Python/audio/input_video.mp4"
raw_audio = "raw_audio.wav"
cleaned_audio = "trimmed_audio.wav"
final_mp3 = "final_audio.mp3"

# Step 1: Extract audio from video
extract_audio(video_file, raw_audio)

# Step 2: Remove silence
cleaned_path = remove_silence(raw_audio, cleaned_audio)

# Step 3: Convert cleaned .wav to .mp3
if cleaned_path:
    convert_wav_to_mp3(cleaned_path, final_mp3)

# Optional cleanup
os.remove(raw_audio)
os.remove(cleaned_audio)

print("🎉 All done.")
