import React, { useState, useEffect } from 'react';

export default function FileUploader() {
  
  // Function to load all meetings
  const loadAllMeetings = async () => {
    try {
      const retrieveRes = await fetch('http://127.0.0.1:8000/retrieve', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          meeting_titles: null  // null will retrieve all meetings
        }),
      });

      if (!retrieveRes.ok) throw new Error('Failed to retrieve meetings');
      const retrieveData = await retrieveRes.json();

      if (retrieveData.results && Array.isArray(retrieveData.results)) {
        console.log("Before sorting:", retrieveData.results);
        // Sort the results to show latest data first - reverse the array to show newest first
        const sortedResults = [...retrieveData.results].reverse();
        console.log("After sorting:", sortedResults);
        setRetrievedData(sortedResults);
      } else {
        console.error("Unexpected results format:", retrieveData);
        setRetrievedData([]);
      }
    } catch (err) {
      console.error('Error loading meetings:', err);
    }
  };

  // Load all meetings when component mounts
  useEffect(() => {
    loadAllMeetings();
  }, []);
  const [fileName, setFileName] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [transcription, setTranscription] = useState('');
  const [retrievedData, setRetrievedData] = useState([]);
const [extractedInfo, setExtractedInfo] = useState(null);

const handleFileChange = async (e) => {
  const file = e.target.files[0];
  if (!file) return;

  setFileName(file.name);
  setUploading(true);

  try {
    // Upload
    const formData = new FormData();
    formData.append('file', file);

    const uploadRes = await fetch('http://127.0.0.1:8000/upload', {
      method: 'POST',
      body: formData,
    });

    if (!uploadRes.ok) throw new Error('File upload failed');
    const { file_path } = await uploadRes.json();

    const isAudio = file.type.startsWith('audio/');
    let audioPath = file_path;

    if (!isAudio) {
      const extractRes = await fetch('http://127.0.0.1:8000/extract-audio', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ video_path: file_path }),
      });

      if (!extractRes.ok) throw new Error('Audio extraction failed');
      const extractData = await extractRes.json();
      audioPath = extractData.path;  // make sure backend returns this correctly
    }

    // Transcribe
    const reqBody = {
      video_path: isAudio ? '' : file_path,
      audio_path: audioPath,
    };

    const transcribeRes = await fetch('http://127.0.0.1:8000/transcribe', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(reqBody),
    });

    if (!transcribeRes.ok) throw new Error('Transcription failed');
    const { transcription } = await transcribeRes.json();
    setTranscription(transcription);

    // ✅ Call /extract-info with transcription + filename
    const extractInfoRes = await fetch('http://127.0.0.1:8000/extract-info', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({
        transcript: transcription,
        audio_file: file.name,
    }),
    });

    if (!extractInfoRes.ok) throw new Error('Info extraction failed');
    const infoData = await extractInfoRes.json();
    console.log("Info extracted:", infoData);
    // setExtractedInfo(infoData.info); // ✅ fix

    // Retrieve all stored meetings
    const retrieveRes = await fetch('http://127.0.0.1:8000/retrieve', {
      method: 'POST',
      headers: {
          'Content-Type': 'application/json',
      },
      body: JSON.stringify({
          meeting_titles: null  // null will retrieve all meetings
      }),
    });

    if (!retrieveRes.ok) throw new Error('Retrieve failed');
    const retrieveData = await retrieveRes.json();

    console.log("Full retrieve data:", retrieveData);

    // Handle the new response structure
    if (retrieveData.results && Array.isArray(retrieveData.results)) {
      // Sort the results to show latest data first - reverse the array to show newest first
      const sortedResults = [...retrieveData.results].reverse();
      setRetrievedData(sortedResults);
    } else {
      console.error("Unexpected results format:", retrieveData);
      setRetrievedData([]);
    }

    // Store the extracted info if available
    if (infoData && infoData.info) {
      setExtractedInfo(infoData.info);
    }
  } catch (err) {
    alert(err.message);
  } finally {
    setUploading(false);
  }
};

return (
  <div className="app-container">
    {/* File Upload Section */}
  <div className="upload-container">
    <div className="upload-inner">
      <label htmlFor="file-upload" className="upload-label">
        {fileName ? `Selected: ${fileName}` : 'Click or drag & drop your audio/video file here'}
      </label>
      <input
        id="file-upload"
        type="file"
        accept="audio/*,video/*"
        onChange={handleFileChange}
        className="upload-input"
      />
    </div>
    {uploading && <p className="uploading-text">Uploading and transcribing...</p>}
  </div>
<hr style={{ margin: '40px 0', borderColor: '#ffffff22' }} />

    {/* Results Table Section */}
    {retrievedData.length > 0 && (
      <div className="retrieved-info-table">
        <h3>Retrieved Documents Table</h3>
        <table border="1" className="info-table">
          <thead>
            <tr>
              <th>Summary</th>
              <th>Discussion Points</th>
              <th>Decisions Made</th>
              <th>Action Items</th>
              <th>Relevant Participants</th>
              <th>Meeting Title</th>
            </tr>
          </thead>
          <tbody>
            {retrievedData.map((row, idx) => (
              <tr key={idx}>
                <td>{row.Summary}</td>
                <td>
                  <ul>
                    {row.Discussion_Points?.map((item, i) => (
                      <li key={i}>{item}</li>
                    ))}
                  </ul>
                </td>
                <td>
                  <ul>
                    {row.Decisions_Made?.map((item, i) => (
                      <li key={i}>{item}</li>
                    ))}
                  </ul>
                </td>
                <td>
                  <ul>
                    {row.Action_Items?.map((item, i) => (
                      <li key={i}>{item}</li>
                    ))}
                  </ul>
                </td>
                <td>
                  <ul>
                    {row.Relevant_Participants?.map((item, i) => (
                      <li key={i}>{item}</li>
                    ))}
                  </ul>
                </td>
                <td>{row.meeting_title}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    )}
  </div>
);

}
