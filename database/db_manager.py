import os
import sqlite3
import json

DB_PATH = 'data/dawahbot.db'

def get_connection():
    os.makedirs('data', exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('CREATE TABLE IF NOT EXISTS quran (id INTEGER PRIMARY KEY AUTOINCREMENT, surah INTEGER, ayah INTEGER, arabic_text TEXT, english_text TEXT, surah_name TEXT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS hadith (id INTEGER PRIMARY KEY AUTOINCREMENT, collection TEXT, hadith_number TEXT, english_text TEXT, arabic_text TEXT, grade TEXT)')
    cursor.execute('CREATE TABLE IF NOT EXISTS youtube_transcripts (id INTEGER PRIMARY KEY AUTOINCREMENT, video_id TEXT, video_title TEXT, video_url TEXT, start_seconds INTEGER, duration INTEGER, transcript_text TEXT)')
    cursor.execute('CREATE VIRTUAL TABLE IF NOT EXISTS youtube_fts USING fts5(video_id UNINDEXED, video_title, video_url UNINDEXED, start_seconds UNINDEXED, transcript_text)')

    conn.commit()
    conn.close()
    print('[OK] Database initialized successfully with FTS5 capability.')

def insert_youtube_chunks(chunks):
    conn = get_connection()
    cursor = conn.cursor()
    count = 0
    for c in chunks:
        cursor.execute('INSERT INTO youtube_transcripts (video_id, video_title, video_url, start_seconds, duration, transcript_text) VALUES (?, ?, ?, ?, ?, ?)', (c['video_id'], c['video_title'], c['video_url'], c['start_seconds'], c['duration'], c['transcript_text']))
        cursor.execute('INSERT INTO youtube_fts (video_id, video_title, video_url, start_seconds, transcript_text) VALUES (?, ?, ?, ?, ?)', (c['video_id'], c['video_title'], c['video_url'], c['start_seconds'], c['transcript_text']))
        count += 1
    conn.commit()
    conn.close()
    print(f'[OK] Inserted {count} timestamp chunks into Database.')

if __name__ == '__main__':
    init_db()
