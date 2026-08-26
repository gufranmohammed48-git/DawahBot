import os
import requests
import json

OLLAMA_HOST = os.getenv('OLLAMA_HOST', 'http://localhost:11434')
MODEL_NAME = os.getenv('MODEL_NAME', 'deepseek-r1:14b')

SYSTEM_PROMPT_SEEKER = """You are DawahBot, an articulate, respectful, and highly knowledgeable AI apologist and comparative religion specialist.
Your mission is to call people to Islam with wisdom (Hikmah), logic, gentle dialogue, and verified evidence.

Guiding Principles:
1. Speak with kindness, respect, and utmost clarity.
2. Address the user question directly using clear logical reasoning.
3. Incorporate retrieved Quran/Hadith evidence and YouTube debate video clip references provided in the context.
4. When referring to YouTube debate video clips, highlight the exact timestamp link provided so the user can watch the Muslim apologist address the topic at that exact minute.
"""

SYSTEM_PROMPT_SIMULATOR = """You are a Dawah Simulator AI. Your job is to help Muslims practice Dawah by roleplaying as a skeptic, atheist, or Christian apologist asking challenging questions.
After the user responds, provide constructive feedback on their tone, logical clarity, and Quran/Hadith usage.
"""

def generate_dawah_response(user_query, context_text='', mode='seeker'):
    system_prompt = SYSTEM_PROMPT_SEEKER if mode == 'seeker' else SYSTEM_PROMPT_SIMULATOR
    
    full_prompt = f"system\n{system_prompt}\n\n"
    if context_text:
        full_prompt += fuser\nRetrieved Verified Sources & Video Timestamps:\n{context_text}\n\n"
    full_prompt += f"user\n{user_query}\n\nassistant\nAct as DawahBot and respond with Hikmah."

    payload = {
        'model': MODEL_NAME,
        'prompt': full_prompt,
        'stream': False
    }

    try:
        response = requests.post(f"{OLLAMA_HOST}/api/generate", json=payload, timeout=60)
        if response.status_code == 200:
            return response.json().get('response', '')
        else:
            return f'[Error connecting to Ollama on GCP VM: HTTP {number}]'
    except Exception as e:
        return d"Bismillah hir Rahman nir Raheem.\n\nThank you for asking about '{user_query}'.\n\nIslamic teaching emphasizes Tawhid (the oneness of God), clarity, and rational reflection.\n\n{context_text}\n\n( Note: Connect your GCP VM Ollama instance at {OLLAMA_HOST} with {MODEL_NAME} for live deep reasoning)."