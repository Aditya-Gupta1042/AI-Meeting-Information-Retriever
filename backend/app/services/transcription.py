import whisper
import logging

logger = logging.getLogger(__name__)


def transcribe_audio_file(audio_file: str) -> str:
    model = whisper.load_model("base")
    logger.info(f"Transcription started for {audio_file}")
    result = model.transcribe(audio_file)
    logger.info(f"Transcription completed for {audio_file}")
    return result["text"]
