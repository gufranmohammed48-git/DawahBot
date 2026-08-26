import os
import sys
import json
import argparse
import subprocess
from youtube_transcript_api import YouTubeTranscriptApi

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def get_videos_from_source(url):
    print(f'[*] Extracting video entries from: {url}')
    cmd = ['yt-dlp', '--flat-playlist', '-J', url]
    videos = []
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        
        entries = data.get('entries', [])
        for entry in entries:
            if not entry or not isinstance(entry, dict):
                continue
            
            entry_type = entry.get('_type')
            e_id = entry.get('id')
            e_title = entry.get('title', 'Debate Video')
            
            if entry_type == 'url' or entry_type == 'playlist':
                sub_url = entry.get('url') or f'https://www.youtube.com/playlist?list={e_id}'
                print(f'    [->] Extracting sub-playlist: {e_title} ({e_id})')
                sub_cmd = ['yt-dlp', '--flat-playlist', '-J', sub_url]
                try:
                    sub_res = subprocess.run(sub_cmd, capture_output=True, text=True, check=True)
                    sub_data = json.loads(sub_res.stdout)
                    for sub_e in sub_data.get('entries', []):
                        if sub_e and sub_e.get('id'):
                            videos.append({
                                'id': sub_e['id'],
                                'title': sub_e.get('title', 'Debate Video'),
                                'url': f'https://www.youtube.com/watch?v={sub_e[ id]}'
                            })
                except Exception as ex:
                    print(f'    [-] Failed sub-playlist {e_id}: {ex}')
            elif e_id:
                videos.append({
                    'id': e_id,
                    'title': e_title,
                    'url': f'https://www.youtube.com/watch?v={e_id}'
                })
        print(f'[+] Extracted {len(videos)} individual video links.')
    except Exception as e:
        print(f'[-] Error extracting from {url}: {e}')

    return videos

def process_transcript_chunks(raw_transcript, video_info, chunk_duration=45.0):
    chunks = []
    current_chunk = []
    current_start = 0.0
    current_length = 0.0

    for item in raw_transcript:
        text = item.get('text', '').strip().replace('\n', ' ')
        start = item.get('start', 0.0)
        duration = item.get('duration', 0.0)

        if not current_chunk:
            current_start = start

        current_chunk.append(text)
        current_length = (start + duration) - current_start

        if current_length >= chunk_duration:
            chunk_text = ' '.join(current_chunk)
            chunks.append({
                'video_id': video_info['id'],
                'video_title': video_info['title'],
                'video_url': f'https://www.youtube.com/watch?v={video_info[id]}&t={int(current_start)}s',
                'start_seconds': int(current_start),
                'duration': int(current_length),
                'transcript_text': chunk_text
            })
            current_chunk = []
            current_start = 0.0

    if current_chunk:
        chunk_text = ' '.join(current_chunk)
        chunks.append({
            'video_id': video_info['id'],
            'video_title': video_info['title'],
            'video_url': f'https://www.youtube.com/watch?v={video_info[id]}&t={int(current_start)}s',
            'start_seconds': int(current_start),
            'duration': int(current_length),
            'transcript_text': chunk_text
        })

    return chunks

def scrape_youtube_sources(source_urls, output_file='data/youtube_transcripts.json'):
    os.makedirs('data', exist_ok=True)
    all_chunks = []

    for url in source_urls:
        videos = get_videos_from_source(url)
        for idx, video in enumerate(videos):
            v_title = video.get('title', 'Debate Video')
            v_id = video.get('id', '')
            print(f'[{idx+1}/{len(videos)}] Fetching Transcript: {v_title} ({v_id})')
            try:
                raw_data = YouTubeTranscriptApi.get_transcript(v_id, languages=['en', 'en-US', 'ar'])
                chunks = process_transcript_chunks(raw_data, video)
                all_chunks.extend(chunks)
                print(f'    [+] Saved {len(chunks)} timestamped chunks.')
            except Exception as e:
                print(f'    [-] Transcript unavailable for {v_id}: {e}')

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_chunks, f, ensure_ascii=False, indent=2)

    print(f'[OK] Successfully saved {len(all_chunks)} timestamp chunks to {output_file}')

    try:
        from database.db_manager import insert_youtube_chunks, init_db
        init_db()
        insert_youtube_chunks(all_chunks)
    except Exception as e:
        print(f'[-] DB Insertion warning: {e}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='DawahBot YouTube Transcript Scraper')
    parser.add_argument('--playlist', type=str, help='YouTube playlist or channel URL')
    args = parser.parse_args()
    target_url = args.playlist or 'https://www.youtube.com/@MuslimOrthodoxy/playlists'
    scrape_youtube_sources([target_url])
