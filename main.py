import ffmpeg

def extract_audio_ffmpeg(video_path, audio_output_path):
    try:
        print(f"Extracting audio from: {video_path}")
        ffmpeg.input(video_path).output(audio_output_path).run()
        print(f"✅ Audio saved to: {audio_output_path}")
    except ffmpeg.Error as e:
        print("❌ ffmpeg error:", e)
    except Exception as e:
        print("❌ General error:", e)

# Example usage
video_file = "D:/Development/Python/audio/input_video.mp4"
audio_output = "D:/Development/Python/audio/output_audio.mp3"
extract_audio_ffmpeg(video_file, audio_output)
