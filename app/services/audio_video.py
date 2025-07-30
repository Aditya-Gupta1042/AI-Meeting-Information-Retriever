import os
from moviepy.editor import VideoFileClip

# FILE_PATH = r"files"

# def extract_audio_from_video(video_path: str, audio_path: str):
def extract_audio_from_video(video_path: str):
    
    # print("Coming...............")
    # video_full_path = os.path.join(FILE_PATH, video_path)
    video_full_path = os.path.join(video_path)
    audio_output_path = os.path.splitext(video_full_path)[0] + "_audio.mp3"  # or .wav
    
    # print(video_full_path) 
    # print(audio_output_path)
    try:
        video = VideoFileClip(video_full_path)
        audio = video.audio
        
        audio.write_audiofile(audio_output_path)
        video.close()
    except Exception as e:
        print(e)
    
    return audio_output_path
    
# extract_audio_from_video(f"video.mp4")