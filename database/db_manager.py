import sqlite3
import os

DB_PATH = 'data/dawahbot.db'

def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quran (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            surah INTEGER,
            ayah INTEGER,
            surah_name TEXT,
            text_arabic TEXT,
            text_english TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS hadith (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            collection TEXT,
            book INTEGER,
            hadith_num INTEGER,
            text_arabic TEXT,
            text_english TEXT,
            grade TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS youtube_transcripts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id TEXT,
            video_title TEXT,
            video_url TEXT,
            start_seconds INTEGER,
            duration INTEGER,
            transcript_text TEXT
        )
    ''')

    cursor.execute('''
        CREATE VIRTUAL TABLE IF NOT EXISTS youtube_fts USING fts5(
            video_id,
            video_title,
            video_url,
            start_seconds UNINDEXED,
            transcript_text
        )
    ''')

    conn.commit()
    conn.close()
    print('[OK] Database initialized successfully with FTS5 capability.')

def insert_youtube_chunks(chunks):
    if not chunks:
        return
    
    conn = get_connection()
    cursor = conn.cursor()

    for chunk in chunks:
        cursor.execute('''
            INSERT INTO youtube_transcripts (video_id, video_title, video_url, start_seconds, duration, transcript_text)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            chunk['video_id'],
            chunk['video_title'],
            chunk['video_url'],
            chunk['start_seconds'],
            chunk['duration'],
            chunk['transcript_text']
        ))

        cursor.execute('''
            INSERT INTO youtube_fts (video_id, video_title, video_url, start_seconds, transcript_text)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            chunk['video_id'],
            chunk['video_title'],
            chunk['video_url'],
            chunk['start_seconds'],
            chunk['transcript_text']
        ))

    conn.commit()
    conn.close()
    print(f'[OK] Inserted {len(chunks)} timestamp chunks into Database.')

if __name__ == '__main__':
    init_db()
