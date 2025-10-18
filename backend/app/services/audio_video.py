import os
import logging
from moviepy.video.io.VideoFileClip import VideoFileClip

logger = logging.getLogger(__name__)

def extract_audio_from_video(video_path: str):
    
    # print("Coming...............")
    # video_full_path = os.path.join(FILE_PATH, video_path)
    # video_path should be the full path to the uploaded video file
    video_full_path = video_path
    # place audio next to video inside the same folder
    base, _ = os.path.splitext(video_full_path)
    audio_output_path = f"{base}_audio.mp3"
    
    
    try:
        video = VideoFileClip(video_full_path)
        try:
            audio = video.audio
            if audio is None:
                # No audio stream present
                logger.error(f"No audio stream found in video: {video_full_path}")
                raise RuntimeError(f"No audio stream found in video: {video_full_path}")

            # Ensure output directory exists
            os.makedirs(os.path.dirname(audio_output_path) or ".", exist_ok=True)

            audio.write_audiofile(audio_output_path)
            logger.info(f"Extracted audio to {audio_output_path}")
            return audio_output_path
        finally:
            # make sure we always close the video object
            try:
                video.close()
            except Exception:
                pass
    except Exception as e:
        logger.exception(f"Failed to extract audio from {video_full_path}: {e}")
        raise