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

3. **Install uv** (for Python package management)
   - Follow instructions at: https://github.com/astral-sh/uv
   ```bash
   pip install uv
   ```

4. **Install Node.js and npm**  
   - Download from: https://nodejs.org/

5. **Python Environment Setup with uv**
   ```bash
   # Create and activate virtual environment
   uv venv
   .venv\Scripts\activate  # On Windows
   # source .venv/bin/activate  # On Unix/macOS

   # Install dependencies from lockfile
   cd backend
   uv sync   # This will use pyproject.toml and uv.lock for exact versions
   ```

6. **Frontend Dependencies**
   ```bash
   cd ui/react-app
   npm install
   ```

---

## 🚀 How to Start

1. **Start Ollama Service**
   ```bash
   # Ensure Ollama is running and the model is pulled
   ollama pull gemma:2b-instruct
   # Start Ollama service (if not running)
   ollama serve
   ```

2. **Start Backend Server**
   ```bash
   # Navigate to backend directory
   cd backend

   # Activate virtual environment
   .venv\Scripts\activate  # On Windows
   # source .venv/bin/activate  # On Unix/macOS

   # Start FastAPI server
   uvicorn app.main:app
   ```

3. **Start Frontend Development Server**
   ```bash
   # Open a new terminal
   cd ui/react-app
   
   # Start React development server
   npm start
   ```

4. **Access the Application**
   - Frontend will be available at: http://localhost:3000
   - Backend API will be available at: http://localhost:8000
   - API documentation will be at: http://localhost:8000/docs

### 🔍 Troubleshooting

- If you see database errors, ensure the `.chroma` directory exists in the backend folder
- If you get module import errors, make sure you're in the correct directory and virtual environment is activated
- For audio/video processing errors, verify FFmpeg is properly installed and in your system PATH
- For LLM-related errors, ensure Ollama service is running and the gemma:2b-instruct model is pulled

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

## 📌 Important Notes

### Environment Management
- Use `uv` for all Python package operations:
  ```bash
  # Install dependencies from lockfile (recommended)
  uv sync
  
  # Add a new package
  uv pip install package_name
  # Then update pyproject.toml with the new dependency
  
  # Update lockfile after changing pyproject.toml
  uv pip compile pyproject.toml -o uv.lock
  ```

### Development
- Always work within the activated virtual environment
- Backend changes will auto-reload with uvicorn
- Frontend changes will auto-reload with npm start

### Data Storage
- Meeting files are stored in `backend/app/services/files/`
- Each meeting gets its own folder named after the file
- ChromaDB stores data in `.chroma/` directory
- SQLite database is in `backend/app/database/meeting.db`

### Performance
- First transcription may be slow as Whisper downloads the model
- For large files:
  - Video uploads may take time for audio extraction
  - Audio transcription time depends on file length
  - LLM processing adds a few seconds per request

---

## 📬 Contribution & Issues

Feel free to open issues or pull requests to contribute or report bugs.



