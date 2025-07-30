import ollama
import re
import json
from app.prompts.prompts import system_prompt, user_prompt

def extract_braced_content(text):
    match = re.search(r'\{.*\}', text, re.DOTALL)
    return match.group(0) if match else None

def extract_information_from_transcript(transcript: str, audio_file: str) -> dict:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt + transcript}
    ]
    
    try:
        response = ollama.chat(model='gemma:2b-instruct', messages=messages)
        content = response['message']['content']
        json_string = extract_braced_content(content)
    except Exception as e:
        print(f"Error in extract_information_from_transcript - {e}")
    json_data = json.loads(json_string)
    json_data["meeting_title"] = audio_file
    
    return json_data
