# AI Meeting Insights Extractor

## 📌 Problem Statement

Build a web application that extracts **actionable insights** from meeting recordings.  
Users should be able to upload audio/video files and receive **structured information** such as:
- Action items  
- Decisions  
- Participants involved  

---

## ⚙️ Tech Stack

- **Frontend**: React + TailwindCSS  
- **Backend**: Python FastAPI  
- **Database**: SQLite  
- **AI Components**:
  - `Whisper` (for transcription)
  - `Ollama` with `gemma:2b-instruct` (for insight extraction)
  - `ChromaDB` (for vector search & storage)

---

## 📁 Project Structure

<pre>
AI Meeting Insights Extractor/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── routes/
│   │   └── api.py
│   ├── services/
│   │   ├── files/
│   │   ├── audio_video.py
│   │   ├── transcription.py
│   │   ├── chroma_service.py
│   │   └── llm_processing.py
│   ├── models/
│   │   └── schemas.py
│   ├── database/
│   │   ├── db_ops.py
│   │   └── meeting.db
│   └── prompts/
│       └── prompts.py
│
├── ui/
│   └── react-app/
│       ├── node_modules/
│       ├── src/
│       │   ├── components/
│       │   │   └── FileUploader.jsx
│       │   ├── App.js
│       │   ├── App.css
│       │   ├── index.js
│       │   ├── index.css
│       │   └── styles.css
│       ├── .gitignore
│       ├── package-lock.json
│       └── package.json
│
└── requirements.txt
</pre>

---

## ✅ Prerequisites

1. **Install Ollama**  
   - Follow installation guide at: https://ollama.com/download  
   - Pull the required model:  
     ```bash
     ollama pull gemma:2b-instruct
     ```

2. **Install FFmpeg** (for Whisper)  
   - Download from: https://ffmpeg.org/download.html  
   - Add the `ffmpeg/bin` directory to your **System Environment Variables → Path**

3. **Python Virtual Environment Setup**  
   - Create and activate a virtual environment:
     ```bash
     python -m venv .venv
     source .venv/bin/activate   # On Windows: .venv\Scripts\activate
     ```
   - Install dependencies:
     ```bash
     pip install -r requirements.txt
     ```

4. **Install Node.js and npm**  
   - Download from: https://nodejs.org/

---

## 🚀 How to Start

Make sure you are in the **root directory**: `AI Meeting Insights Extractor/`

### ▶️ Backend (FastAPI)
```bash
uvicorn app.main:app --reload
```

### ▶️ Frontend (React)

```bash
cd ui/react-app
npm install
npm start
```

---

## 🔗 API Endpoints

* **Base URL**: `http://127.0.0.1:8000/`

| Endpoint         | Description                                                                                          |
| ---------------- | ---------------------------------------------------------------------------------------------------- |
| `/upload`        | Upload audio/video files (stored locally in `files/`)                                                |
| `/extract-audio` | Extracts audio from uploaded video file                                                              |
| `/transcribe`    | Transcribes audio using Whisper                                                                      |
| `/extract-info`  | Sends transcript to LLM (`gemma:2b-instruct`) to extract insights                                    |
| `/store`         | Stores the extracted info in ChromaDB                                                                |
| `/retrieve`      | Retrieves insights:<br/>• By `meeting_title` keywords (if provided)<br/>• Returns all data otherwise |

---

## 🔄 Workflow

1. **User uploads** an audio/video file from the frontend
2. **System checks** the type:

   * If video → Extract audio → Transcribe
   * If audio → Transcribe directly
3. **Transcript** is sent to LLM for insight extraction
4. Extracted information is **stored in ChromaDB**
5. Data is **retrieved** and displayed in tabular format on the frontend

---

## 🧠 AI Models Used

* **Whisper**: for transcription
* **Gemma 2B (via Ollama)**: for insight extraction
  *(Make sure the Ollama service is running and model is pulled)*
* **ChromaDB**: for storing and querying structured insights

---

## 📌 Notes

* Always activate the `.venv` before running backend:

  ```bash
  source .venv/bin/activate   # Windows: .venv\Scripts\activate
  ```

* Ensure `ffmpeg` is in your system path for local Whisper transcription.

* Ollama must be running in the background for the LLM-related endpoints to work.

---

## 📬 Contribution & Issues

Feel free to open issues or pull requests to contribute or report bugs.



