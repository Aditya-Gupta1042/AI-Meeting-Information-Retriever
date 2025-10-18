import ollama
import re
import json
import logging
from app.prompts.prompts import system_prompt, user_prompt

logger = logging.getLogger(__name__)

def extract_braced_content(text):
    match = re.search(r'\{.*\}', text, re.DOTALL)
    return match.group(0) if match else None

def extract_information_from_transcript(transcript: str, audio_file: str) -> dict:
    logger.info(f"Processing transcript for file: {audio_file}")
    # logger.info(f"Transcript content: {transcript}")

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt + transcript}
    ]
    
    try:
        logger.info("Sending request to LLM...")
        response = ollama.chat(model='gemma:2b-instruct', messages=messages)
        content = response['message']['content']
        # logger.info(f"Raw LLM response: {content}")
        logger.info(f"Raw LLM response received.")
        
        json_string = extract_braced_content(content)
        # logger.info(f"Extracted JSON string: {json_string}")
        logger.info(f"Extracted JSON string length: {len(json_string) if json_string else 'None'}") 

        if not json_string:
            logger.error(f"LLM returned unexpected format: {content}")
            return {
                "error": "unexpected_format",
                "raw": content,
                "meeting_title": audio_file
            }
            
        # Try to fix common JSON issues before parsing
        json_string = (
            json_string
            .replace('...', '"]')  # Replace ellipses with array closure
            .replace('",\n    ]', '"]')  # Fix trailing commas
            .replace('",\n]', '"]')  # Fix trailing commas (another format)
        )
        
        # Check and fix missing array closures
        if '"Relevant_Participants": [' in json_string and not json_string.rstrip().endswith('}'):
            json_string = json_string.rstrip() + ']}'
        elif '"Relevant_Participants": [' in json_string and json_string.rstrip().endswith('"}'):
            # Insert missing array closure before final brace
            json_string = json_string.rstrip()[:-1] + ']}'
        
        try:
            json_data = json.loads(json_string)
            
            # Ensure all required fields exist with proper types
            template = {
                "Summary": "",
                "Discussion_Points": [],
                "Decisions_Made": [],
                "Action_Items": [],
                "Relevant_Participants": []
            }
            
            # Convert old field names to new ones if needed
            if "Discussion Points" in json_data:
                json_data["Discussion_Points"] = json_data.pop("Discussion Points")
            if "Decisions Made" in json_data:
                json_data["Decisions_Made"] = json_data.pop("Decisions Made")
            if "Action Items" in json_data:
                json_data["Action_Items"] = json_data.pop("Action Items")
            if "Relevant Participants" in json_data:
                json_data["Relevant_Participants"] = json_data.pop("Relevant Participants")
            
            # Fill in missing fields with defaults
            for key, default in template.items():
                if key not in json_data:
                    json_data[key] = default
                # Ensure arrays are arrays
                if isinstance(default, list) and not isinstance(json_data[key], list):
                    json_data[key] = []
            
            json_data["meeting_title"] = audio_file
            return json_data
            
        except json.JSONDecodeError as jde:
            logger.error(f"Failed to decode JSON from LLM output: {json_string}")
            logger.error(f"JSON error: {str(jde)}")
            return {
                "error": "invalid_json",
                "raw": json_string,
                "meeting_title": audio_file
            }
            
    except Exception as e:
        logger.exception("Error in extract_information_from_transcript")
        return {
            "error": "llm_error",
            "message": str(e),
            "meeting_title": audio_file
        }
