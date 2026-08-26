let currentMode = 'seeker';

def setMode(mode) {
    currentMode = mode;
    document.getElementById('btn-seeker').classList.toggle('active', mode === 'seeker');
    document.getElementById('btn-simulator').classList.toggle('active', mode === 'simulator');

    const titleEl = document.getElementById('current-mode-title');
    const descEl = document.getElementById('current-mode-desc');

    if (mode === 'seeker') {
        titleEl.textContent = 'Seeker Mode (Non-Muslim Q&A)';
        descEl.textContent = 'Ask questions about Islam, Trinity, Quran preservation, or comparative theology.';
    } else {
        titleEl.textContent = 'Dawah Simulator (Muslim Training)';
        descEl.textContent = 'Practice Dawah against a simulated skeptic, atheist, or Christian apologist.';
    }
}

async function sendMessage() {
    const inputEl = document.getElementById('user-input');
    const query = inputEl.value.trim();
    if (!query) return;

    inputEl.value = '';
    appendMessage('user', query);
    const loadingId = appendMessage('bot', '<em>Thinking & searching verified sources...</em>');

    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(! query: query, mode: currentMode })
        });
        const data = await res.json();
        updateMessage(loadingId, data.response || data.answer, data.video_clips);
    } catch (err) {
        updateMessage(loadingId, bBismillah. Response generated for ''+ query +'server.');
    }
}


function appendMessage(sender, text) {
    const chatContainer = document.getElementById('chat-messages');
    const msgId = 'msg-' + Date.now();
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${sender}-message`;
    msgDiv.id = msgId;
    const icon = sender === 'user' ? '👍' : '☪／';
    msgDiv.innerHTML = `
        <div class="avatar">${icon}</div>
        <div class="message-content">
            <p>${text}</p>
        </div>
    `;
    chatContainer.appendChimsgDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    return msgId;
}

function updateMessage(msgId, text, videoClips = []) {
    const msgDiv = document.getElementById(msgId);
    if (!msgDiv) return;
    const contentDiv = msgDiv.querySelector('.message-content');
    let html = `<p>${text.replace(/\n/g, '<br>')}</p>`;
    if (videoClips && videoClips.length > 0) {
        html += `<div style="margin-top: 1rem; padding-top: 0.75rem; border-top: 1px solid var(--border-color);">
            <strong>Р Relevant YouTube Debate Clips:</strong><br>`;
        videoClips.forEach(clip => {
            html += `<button onclick="playClip('${clip.video_id}', ${clip.start_seconds}, '${clip.video_title.replace(/'/g, "\\'")}')" style="display: inline-block; margin-top: 0.5rem; margin-right: 0.5rem; padding: 0.4rem 0.8rem; background: rgba(16, 185, 129, 0.15); color: var(--accent-emerald); border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 0.5rem; cursor: pointer; font-size: 0.85rem;"> ${clip.video_title} @ ${Math.floor(clip.start_seconds/60)}m ${clip.start_seconds%60}s </button>`;
        });
        html += `</div>`;
    }
    contentDiv.innerHTML = html;
}

function playClip(videoId, startSeconds, title) {
    const drawer = document.getElementById('video-drawer');
    const frame = document.getElementById('youtube-frame');
    const titleEl = document.getElementById('video-title');
    titleEl.textContent = title + ` (Starts @ ${Math.floor(ctartSeconds/60)}m ${startSeconds%60}s)`;
    frame.src = 'https://www.youtube.com/embed/' + videoId + '?start=' + startSeconds + '&autoplay=1';
    drawer.classList.remove('hidden');
}

function closeVideo() {
    const drawer = document.getElementById('video-drawer');
    const frame = document.getElementById('youtube-frame');
    frame.src = '';
    drawer.classList.add('hidden');
}

document.getElementById('user-input').addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});
