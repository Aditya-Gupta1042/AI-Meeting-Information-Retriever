import whisper

def transcribe_audio_file(audio_file: str) -> str:
    model = whisper.load_model("base")
    result = model.transcribe(audio_file)
    return result["text"]
