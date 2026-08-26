index_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DawahBot AI — Next-Gen Islamic Comparative Religion & Apologetics</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Fira+Code:wght@400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <!-- Ambient Background Lighting -->
    <div class="ambient-glow"></div>
    <div class="grid-pattern"></div>

    <div class="app-container">
        <!-- Sidebar Navigation (21st.dev Glass Drawer Style) -->
        <aside class="sidebar">
            <div class="brand-header">
                <div class="brand-logo-wrapper">
                    <div class="brand-logo">☪️</div>
                    <div class="logo-glow"></div>
                </div>
                <div class="brand-details">
                    <h1>DawahBot <span class="badge-pro">PRO</span></h1>
                    <span class="model-badge"><span class="pulse-dot"></span> DeepSeek-R1-Distill</span>
                </div>
            </div>

            <div class="sidebar-section">
                <span class="section-label">SELECT MODE</span>
                <div class="mode-cards">
                    <div class="mode-card active" id="mode-seeker" onclick="switchMode('seeker')">
                        <div class="mode-icon">🤝</div>
                        <div class="mode-info">
                            <h3>Seeker Mode</h3>
                            <p>Non-Muslim Q&A & Theology</p>
                        </div>
                        <div class="active-indicator"></div>
                    </div>
                    <div class="mode-card" id="mode-simulator" onclick="switchMode('simulator')">
                        <div class="mode-icon">🎓</div>
                        <div class="mode-info">
                            <h3>Dawah Simulator</h3>
                            <p>Practice Against Skeptics</p>
                        </div>
                        <div class="active-indicator"></div>
                    </div>
                </div>
            </div>

            <div class="sidebar-section">
                <span class="section-label">SUGGESTED DEBATE TOPICS</span>
                <div class="topic-pills">
                    <button class="pill-btn" onclick="quickPrompt('Is the Quran textually preserved?')">
                        <span class="pill-icon">📖</span>
                        <span>Quran Preservation</span>
                    </button>
                    <button class="pill-btn" onclick="quickPrompt('Logical refutation of the Trinity')">
                        <span class="pill-icon">✝️</span>
                        <span>Trinity Rebuttal</span>
                    </button>
                    <button class="pill-btn" onclick="quickPrompt('Scientific facts in the Quran')">
                        <span class="pill-icon">🔬</span>
                        <span>Scientific Signs</span>
                    </button>
                    <button class="pill-btn" onclick="quickPrompt('Prophecies of Muhammad in Biblical texts')">
                        <span class="pill-icon">📜</span>
                        <span>Biblical Prophecies</span>
                    </button>
                    <button class="pill-btn" onclick="quickPrompt('Act as a Christian skeptic asking about morality')">
                        <span class="pill-icon">🎭</span>
                        <span>Practice Roleplay</span>
                    </button>
                </div>
            </div>

            <div class="sidebar-footer">
                <div class="status-card">
                    <div class="status-indicator">
                        <span class="status-dot green"></span>
                        <span class="status-text">DeepSeek-R1 Engine Online</span>
                    </div>
                    <span class="version-tag">v2.4 • 21st.dev UI</span>
                </div>
            </div>
        </aside>

        <!-- Main Workspace -->
        <main class="chat-workspace">
            <!-- Top Glass Header -->
            <header class="workspace-header">
                <div class="header-left">
                    <div class="mode-chip" id="header-mode-chip">🤝 Seeker Mode</div>
                    <h2 id="active-mode-title">Seeker Mode (Comparative Religion)</h2>
                </div>
                <div class="header-right">
                    <button class="action-btn" onclick="clearChat()">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="3 6 5 6 21 6"></polyline><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path></svg>
                        <span>Clear Session</span>
                    </button>
                </div>
            </header>

            <!-- Chat Messages Window -->
            <div class="chat-messages" id="chat-messages">
                <!-- Welcome Card -->
                <div class="message-wrapper bot">
                    <div class="avatar">☪️</div>
                    <div class="message-bubble glass-card">
                        <div class="message-header">
                            <span>DawahBot AI</span>
                            <span class="timestamp-badge">Verified RAG Engine</span>
                        </div>
                        <div class="message-body">
                            <p class="bismillah">Bismillah hir Rahman nir Raheem.</p>
                            <p>Welcome to <strong>DawahBot AI</strong>. Ask any question regarding Islam, Tawheed, Biblical comparative theology, or Quranic preservation.</p>
                            <p>Relevant debate video clips automatically play at the <strong>exact minute timestamp (`?t=X`)</strong>.</p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Video Player Modal Overlay (21st.dev Cinema Drawer) -->
            <div class="video-modal hidden" id="video-modal">
                <div class="modal-backdrop" onclick="closeVideoModal()"></div>
                <div class="modal-content glass-card">
                    <div class="modal-header">
                        <div class="modal-title">
                            <span class="play-badge">▶ PLAYING CLIP</span>
                            <h4 id="video-modal-title">Debate Video Clip</h4>
                        </div>
                        <button class="modal-close" onclick="closeVideoModal()">✖</button>
                    </div>
                    <div class="iframe-wrapper">
                        <iframe id="youtube-player" src="" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                    </div>
                </div>
            </div>

            <!-- Bottom Floating 21st.dev Glass Input Bar -->
            <div class="input-wrapper">
                <div class="input-container glass-card">
                    <div class="input-toolbar">
                        <div class="tool-tags">
                            <span class="tool-tag active">🧠 DeepSeek-R1 14B/8B</span>
                            <span class="tool-tag">⚡ Fast RAG Retrieval</span>
                            <span class="tool-tag">📺 Timestamp Match</span>
                        </div>
                    </div>
                    <div class="input-box">
                        <textarea id="user-query" placeholder="Ask any question or debate topic (e.g. Is the Quran textually preserved?)..." rows="1"></textarea>
                        <button class="send-button" id="send-btn" onclick="handleSend()">
                            <span>Send</span>
                            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="22" y1="2" x2="11" y2="13"></line><polygon points="22 2 15 22 11 13 2 9 22 2"></polygon></svg>
                        </button>
                    </div>
                </div>
            </div>
        </main>
    </div>

    <script src="app.js"></script>
</body>
</html>
"""

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)
print('[OK] Updated frontend/index.html with 21st.dev UI structure')
"""
with open('apply_21st_design.py', 'w', encoding='utf-8') as f:
    f.write(code)
print('[OK] Created apply_21st_design.py')
