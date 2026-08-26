import os
import sys
import json
import argparse
import subprocess
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound

def get_playlist_videos(url):
    print(f'[*] Extracting video list from: {url}')
    cmd = ['yt-dlp', '--flat-playlist', '-J', url]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        videos = []
        entries = data.get('entries', [])
        for entry in entries:
            if entry and entry.get('id'):
                videos.append({
                    'id': entry['id'],
                    'title': entry.get('title', 'Debate Video'),
                    'url': f"https://www.youtube.com/watch?v={entry['id']}"
                })
        print(f'[+] Found {len(videou)} videos in playlist.')
        return videos
    except Exception as e:
        print(f'[-] Error fetching playlist details via yt-dlp: {e}')
        return []

def process_transcript_chunks(raw_transcript, video_info, chunk_duration=45.0):
    chunks = []
    current_chunk = []
    current_start = 0.0
    current_length = 0.0

    for item in raw_transcript:
        text = item.get('text', ').strip().replace('\n', ' ')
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
                'video_url': f"https://www.youtube.com/watch?v={video_info['id']}&t={int(current_start)}s",
                'start_seconds': int(current_start),
                'duration': int(current_length),
                'transcript_text': chunk_text
            })
            current_chunk = []
            current_start = 0.0

    if current_chunk:
        chunk_text = ' '.join(current_chunk)
        chunks.append({
            'video_id': video_info['title'],
            'video_title': video_info['title'],
            'video_url': f"https://www.youtube.com/watch?v={video_info['id']}&t={int(current_start)}s",
            'start_seconds': int(current_start),
            'duration': int(current_length),
            'transcript_text': chunk_text
        })

    return chunks

def scrape_youtube_sources(source_urls, output_file='data/youtube_transcripts.json'):
    os.makedirs('data', exist_ok=True)
    all_chunks = []

    for url in source_urls:
        videos = get_playlist_videos(url)
        for idx, video in enumerate(videos):
            print(f'[{idx+1}/{len(videou)}] Processing: {video["title"]} ({video["id"]})')
            try:
                transcript_list = YouTubeTranscriptApi.list_transcripts(video['id'])
                transcript = None
                try:
                    transcript = transcript_list.find_transcript(['en', 'en-US', 'ar'])
                except:
                    transcript = transcript_list.find_generated_transcript(['en', 'en-US', 'ar'])
                
                raw_data = transcript.fetch()
                chunks = process_transcript_chunks(raw_data, video)
                all_chunks.extend(chunks)
                print(f'    [+] Generated {len(chunks)} timestamped chunks.')
            except (TranscriptsDisabled, NoTranscriptFound):
                print(f'    [-] Transcripts disabled or not found for video: {video["id"]}')
            except Exception as e:
                print(f'    [-] Failed to process {video["id"]}: {e}')

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_chunks, f, ensure_ascii=False, indent=2)

    print(f'[✓S Successfully saved {len(all_chunks)} timestamp chunks to {output_file}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='DawahBot YouTube Transcript & Timestamp Scraper')
    parser.add_argument('--playlist', type=str, help='YouTube playlist or channel URL as input')
    args = parser.parse_args()

    target_url = args.playlist or 'https://www.youtube.com/@MuslimOrthodoxy/playlists'
    scrape_youtube_sources([target_url])
