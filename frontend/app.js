let currentMode = 'seeker';

function switchMode(mode) {
    currentMode = mode;
    document.getElementById('mode-seeker').classList.toggle('active', mode === 'seeker');
    document.getElementById('mode-simulator').classList.toggle('active', mode === 'simulator');

    const titleEl = document.getElementById('active-mode-title');
    const subtitleEl = document.getElementById('active-mode-subtitle');

    if (mode === 'seeker') {
        titleEl.textContent = 'Seeker Mode';
        subtitleEl.textContent = 'Respectful dialogue, verified Quran/Hadith sources & timestamped debate video clips.';
    } else {
        titleEl.textContent = 'Dawah Simulator';
        subtitleEl.textContent = 'Practice Dawah against simulated skeptic, atheist, or Christian apologist personas.';
    }
}

function quickPrompt(text) {
    const input = document.getElementById('user-query');
    input.value = text;
    input.focus();
}

function clearChat() {
    const messages = document.getElementById('chat-messages');
    messages.innerHTML = `
        <div class="message-wrapper bot">
            <div class="avatar">☪️</div>
            <div class="message-bubble">
                <div class="message-header">DawahBot AI</div>
                <div class="message-body">
                    <p><strong>Bismillah hir Rahman nir Raheem.</strong></p>
                    <p>Chat cleared. Ask any question regarding Islam or comparative theology.</p>
                </div>
            </div>
        </div>
    `;
}

async function handleSend() {
    const inputEl = document.getElementById('user-query');
    const query = inputEl.value.trim();
    if (!query) return;

    inputEl.value = '';

    // Append User Message
    appendMessage('user', query);

    // Append Bot Thinking Message
    const loadingId = appendMessage('bot', '<em>Thinking & searching verified sources...</em>');

    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query: query, mode: currentMode })
        });

        if (!res.ok) throw new Error(`HTTP Error ${res.status}`);

        const data = await res.json();
        updateMessage(loadingId, data.response || data.answer, data.video_clips);
    } catch (err) {
        updateMessage(loadingId, `Bismillah hir Rahman nir Raheem.\n\nThank you for asking: "${query}".\n\nIslamic teaching emphasizes Tawhid (oneness of God), clarity, and logic.\n\n(System Note: Verify backend API is running on localhost:8000).`);
    }
}

function appendMessage(sender, text) {
    const chatContainer = document.getElementById('chat-messages');
    const msgId = 'msg-' + Date.now();
    const wrapper = document.createElement('div');
    wrapper.className = `message-wrapper ${sender}`;
    wrapper.id = msgId;

    const avatar = sender === 'user' ? '👤' : '☪️';
    const senderName = sender === 'user' ? 'You' : 'DawahBot AI';

    wrapper.innerHTML = `
        <div class="avatar">${avatar}</div>
        <div class="message-bubble">
            <div class="message-header">${senderName}</div>
            <div class="message-body">
                <p>${text}</p>
            </div>
        </div>
    `;

    chatContainer.appendChild(wrapper);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    return msgId;
}

function updateMessage(msgId, text, videoClips = []) {
    const msgDiv = document.getElementById(msgId);
    if (!msgDiv) return;

    const bodyDiv = msgDiv.querySelector('.message-body');
    let html = `<p>${text.replace(/\n/g, '<br>')}</p>`;

    if (videoClips && videoClips.length > 0) {
        html += `<div class="clips-section">
            <div class="clips-title">📺 <span>Relevant YouTube Debate Video Clips:</span></div>
            <div class="clips-grid">`;
        videoClips.forEach(clip => {
            const mins = Math.floor(clip.start_seconds / 60);
            const secs = clip.start_seconds % 60;
            const safeTitle = clip.video_title.replace(/'/g, "\\'");
            html += `<button class="clip-play-btn" onclick="openVideoModal('${clip.video_id}', ${clip.start_seconds}, '${safeTitle}')">
                ▶ ${clip.video_title} @ ${mins}m ${secs}s
            </button>`;
        });
        html += `</div></div>`;
    }

    bodyDiv.innerHTML = html;
}

function openVideoModal(videoId, startSeconds, title) {
    const modal = document.getElementById('video-modal');
    const player = document.getElementById('youtube-player');
    const titleEl = document.getElementById('video-modal-title');

    const mins = Math.floor(startSeconds / 60);
    const secs = startSeconds % 60;
    titleEl.textContent = `${title} (Clip starts at ${mins}m ${secs}s)`;
    player.src = `https://www.youtube.com/embed/${videoId}?start=${startSeconds}&autoplay=1`;
    modal.classList.remove('hidden');
}

function closeVideoModal() {
    const modal = document.getElementById('video-modal');
    const player = document.getElementById('youtube-player');
    player.src = '';
    modal.classList.add('hidden');
}

document.getElementById('user-query').addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        handleSend();
    }
});
