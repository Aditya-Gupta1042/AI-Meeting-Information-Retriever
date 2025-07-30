import React from 'react';
import FileUploader from './components/FileUploader';

export default function App() {
  return (
    <div className="app-container">
      <header className="app-header">
        <h1>Welcome User!</h1>
        <p>Upload your audio/video file below:</p>
      </header>
      <FileUploader />
    </div>
  );
}
