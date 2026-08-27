import os
import sys
import json
import sqlite3
import urllib.request

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from database.db_manager import init_db, get_connection

QURAN_API_URL = "https://cdn.jsdelivr.net/npm/quran-json@3.1.2/dist/quran.json"

def fetch_and_ingest_quran():
    print("[*] Fetching complete Quran dataset (114 Surahs)...")
    try:
        req = urllib.request.Request(QURAN_API_URL, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            surahs = json.loads(response.read().decode('utf-8'))
            
        print(f"[+] Loaded {len(surahs)} Surahs. Ingesting into SQLite DB...")
        init_db()
        conn = get_connection()
        cursor = conn.cursor()
        
        verse_count = 0
        for surah in surahs:
            s_num = surah.get('id')
            s_name = surah.get('name')
            s_translit = surah.get('transliteration')
            verses = surah.get('verses', [])
            
            for verse in verses:
                a_num = verse.get('id')
                ar_text = verse.get('text', '')
                en_text = verse.get('translation', '')
                
                cursor.execute('''
                    INSERT OR REPLACE INTO quran (surah, ayah, surah_name, text_arabic, text_english)
                    VALUES (?, ?, ?, ?, ?)
                ''', (s_num, a_num, f"Surah {s_translit} ({s_name})", ar_text, en_text))
                
                cursor.execute('''
                    INSERT INTO youtube_fts (video_id, video_title, video_url, start_seconds, transcript_text)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    f"quran_{s_num}_{a_num}",
                    f"Surah {s_translit} ({s_num}:{a_num})",
                    f"https://quran.com/{s_num}/{a_num}",
                    0,
                    f"Quran {s_num}:{a_num} - {en_text} (Arabic: {ar_text})"
                ))
                verse_count += 1
                
        conn.commit()
        conn.close()
        print(f"[OK] Successfully ingested {verse_count} Quranic verses into data/dawahbot.db!")
    except Exception as e:
        print(f"[-] Quran Ingestion Error: {e}")

if __name__ == '__main__':
    fetch_and_ingest_quran()
