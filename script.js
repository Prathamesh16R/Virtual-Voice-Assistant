document.addEventListener('DOMContentLoaded', function() {
    const speakButton = document.getElementById('speak-btn');
    const textInput = document.getElementById('text-input');
    const audioOutput = document.getElementById('audio-output');

    speakButton.addEventListener('click', function() {
        const text = textInput.value.trim();
        if (text) {
            textToSpeech(text);
        } else {
            alert('Please enter some text to speak.');
        }
    });

    function textToSpeech(text) {
        const voice = 'en-US-EricNeural';
        const command = `edge-tts --voice "${voice}" --text "${text}" --write-media "audio/output.mp3"`;
        const audioPath = 'audio/output.mp3';

        fetch('/synthesize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ command })
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            return response.blob();
        })
        .then(blob => {
            const blobUrl = URL.createObjectURL(blob);
            audioOutput.src = blobUrl;
            audioOutput.play();
        })
        .catch(error => {
            console.error('There was a problem with the fetch operation:', error);
        });
    }
});
