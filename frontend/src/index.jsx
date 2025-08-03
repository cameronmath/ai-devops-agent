import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';
import axios from 'axios';

function App() {
    const [prompt, setPrompt] = useState('');
    const [output, setOutput] = useState('');

    const sendPrompt = async () => {
        const res = await axios.post('/think', { prompt });
        setOutput(res.data.response);
    };

    return (
        <div>
            <h2>AI DevOps Assistant</h2>
            <textarea value={prompt} onChange={e => setPrompt(e.target.value)} rows={4} cols={50} />
            <br />
            <button onClick={sendPrompt}>Ask</button>
            <pre>{output}</pre>
        </div>
    );
}

const root = createRoot(document.getElementById("root"));
root.render(<App />);
