let currentMode = 'seeker';

function switchMode(mode) {
    currentMode = mode;
    document.getElementById('mode-seeker').classList.toggle('active', mode === 'seeker');
    document.getElementById('mode-simulator').classList.toggle('active', mode === 'simulator');

    const titleEl = document.getElementById('active-mode-title');
    const chipEl = document.getElementById('header-mode-chip');

    if (mode === 'seeker') {
        titleEl.textContent = 'Seeker Mode (Comparative Religion)';
        chipEl.textContent = '🤝 Seeker Mode';
    } else {
        titleEl.textContent = 'Dawah Simulator (Apologetics Roleplay)';
        chipEl.textContent = '🎓 Dawah Simulator';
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
            <div class="message-bubble glass-card">
                <div class="message-header">
                    <span>DawahBot AI</span>
                    <span class="timestamp-badge">Cleared Session</span>
                </div>
                <div class="message-body">
                    <p class="bismillah">Bismillah hir Rahman nir Raheem.</p>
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

    appendMessage('user', query);
    const loadingId = appendMessage('bot', '<em>Searching verified Quran/Hadith RAG index & generating response...</em>');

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
    const glassClass = sender === 'user' ? '' : 'glass-card';

    wrapper.innerHTML = `
        <div class="avatar">${avatar}</div>
        <div class="message-bubble ${glassClass}">
            <div class="message-header">
                <span>${senderName}</span>
                <span class="timestamp-badge">${new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</span>
            </div>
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
    let formattedText = text;

    // Check for DeepSeek-R1 <think> block
    let thoughtHtml = '';
    if (formattedText.includes('<think>')) {
        const parts = formattedText.split('</think>');
        const thoughtRaw = parts[0].replace('<think>', '').trim();
        formattedText = parts.slice(1).join('</think>').trim();
        thoughtHtml = `
            <details class="thought-panel">
                <summary class="thought-summary">🧠 DeepSeek-R1 Thought Process (Click to expand)</summary>
                <div class="thought-content">${thoughtRaw.replace(/\n/g, '<br>')}</div>
            </details>
        `;
    }

    let html = thoughtHtml + `<p>${formattedText.replace(/\n/g, '<br>')}</p>`;

    if (videoClips && videoClips.length > 0) {
        html += `<div class="clips-section">
            <div class="clips-title">📺 <span>Relevant YouTube Debate Video Clips:</span></div>
            <div class="clips-grid">`;
        videoClips.forEach(clip => {
            const mins = Math.floor(clip.start_seconds / 60);
            const secs = clip.start_seconds % 60;
            const safeTitle = clip.video_title.replace(/'/g, "\\'");
            html += `
                <div class="clip-card" onclick="openVideoModal('${clip.video_id}', ${clip.start_seconds}, '${safeTitle}')">
                    <div class="play-icon-bubble">▶</div>
                    <div class="clip-info">
                        <span class="clip-title">${clip.video_title}</span>
                        <span class="clip-time">Starts @ ${mins}m ${secs}s</span>
                    </div>
                </div>
            `;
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
    titleEl.textContent = `${title} (Clip starts @ ${mins}m ${secs}s)`;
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
