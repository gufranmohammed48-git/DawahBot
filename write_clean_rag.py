code = """import sqlite3
import json
import os
import re

DB_PATH = 'data/dawahbot.db'

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def clean_query(query):
    cleaned = re.sub(r'[^a-zA-Z0-9]', ' ', query)
    words = cleaned.split()
    return ' OR '.join(words) if words else query

def search_youtube_timestamps(query, limit=3):
    if not os.path.exists(DB_PATH):
        return []
    
    conn = get_connection()
    cursor = conn.cursor()

    fts_query = clean_query(query)
    sql = 'SELECT video_id, video_title, video_url, start_seconds, transcript_text FROM youtube_fts WHERE youtube_fts MATCH ? ORDER BY rank LIMIT ?'
    
    results = []
    try:
        cursor.execute(sql, (fts_query, limit))
        rows = cursor.fetchall()
        for r in rows:
            results.append({
                'video_id': r['video_id'],
                'video_title': r['video_title'],
                'video_url': r['video_url'],
                'start_seconds': r['start_seconds'],
                'transcript_text': r['transcript_text']
            })
    except Exception as e:
        print(f'[-] FTS Search error: {e}')

    conn.close()
    return results

def get_retrieved_context(query):
    video_clips = search_youtube_timestamps(query)
    context_str = ""

    if video_clips:
        context_str += "### Relevant Debate Video Clips & Timestamps:\\n"
        for clip in video_clips:
            v_title = clip['video_title']
            v_url = clip['video_url']
            v_excerpt = clip['transcript_text'][:250]
            context_str += f"- Title: {v_title}\\n  Timestamp Link: {v_url}\\n  Excerpt: \\"{v_excerpt}...\\"\\n\\n"

    return {
        'context_text': context_str,
        'video_clips': video_clips
    }
"""
with open('core/rag_engine.py', 'w', encoding='utf-8') as f:
    f.write(code)
print('[OK] Perfectly created core/rag_engine.py')
