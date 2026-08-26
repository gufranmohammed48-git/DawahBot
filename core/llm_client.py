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
    
    payload = {
        'model': MODEL_NAME,
        'messages': [
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': f"Context Data:\n{context_text}\n\nUser Query: {user_query}" if context_text else user_query}
        ],
        'stream': False
    }

    try:
        res = requests.post(f"{OLLAMA_HOST}/api/chat", json=payload, timeout=5)
        if res.status_code == 200:
            msg = res.json().get('message', {})
            if isinstance(msg, dict) and msg.get('content'):
                return msg.get('content')
    except Exception:
        pass

    gen_payload = {
        'model': MODEL_NAME,
        'prompt': f"System: {system_prompt}\n\nContext:\n{context_text}\n\nUser: {user_query}\nAssistant:",
        'stream': False
    }
    try:
        res = requests.post(f"{OLLAMA_HOST}/api/generate", json=gen_payload, timeout=5)
        if res.status_code == 200:
            content = res.json().get('response')
            if content:
                return content
    except Exception:
        pass

    return build_fallback_response(user_query, context_text, mode)

def build_fallback_response(user_query, context_text, mode):
    q_lower = user_query.lower()
    
    if mode == 'simulator':
        return f"**[Dawah Simulator Persona]**\n\n\"Thank you for sharing your perspective on '{user_query}'. As someone questioning religion, I often wonder: how can we be sure about textual claims made centuries ago without original manuscripts?\"\n\n---\n💡 **Dawah Feedback:** You raised a good point. Next, emphasize manuscript preservation (e.g., Sana'a, Birmingham manuscripts) and continuous oral transmission (Tawatur)."

    intro = "Bismillah hir Rahman nir Raheem.\n\nThank you for reaching out with your question.\n\n"
    
    if "preserved" in q_lower or "quran" in q_lower:
        ans = (
            intro +
            "Islamic theology establishes that the Quran has been preserved textually and orally since its revelation to Prophet Muhammad (peace be upon him).\n\n"
            "**Key Points of Preservation:**\n"
            "1. **Dual Preservation (Oral & Written):** Millions of Muslims (Huffaz) memorized the entire Quran letter-for-letter in continuous chains of transmission (Tawatur).\n"
            "2. **Early Manuscripts:** Radiocarbon-dated early manuscripts (such as the Birmingham Quran manuscript dated to 568–645 CE) match the exact text recited today.\n"
            "3. **Standardization:** Caliph Uthman ibn Affan (RA) distributed standardized official codices across major Islamic capitals.\n\n"
        )
    elif "trinity" in q_lower or "jesus" in q_lower or "god" in q_lower:
        ans = (
            intro +
            "Islam holds a strict, purely monotheistic view of God known as **Tawhid** (Surah Ikhlas 112:1-4).\n\n"
            "**Logical & Theological Perspective:**\n"
            "1. **Absolute Monotheism:** God is One, Eternal, Unbegotten, and without partners or equals.\n"
            "2. **The Status of Jesus (Isa AS):** In Islam, Jesus is a revered Prophet and Messenger of God, born of the Virgin Mary, but not divine or the son of God.\n"
            "3. **Rational Reflection:** Divine perfection implies self-sufficiency; God does not experience human weakness or mortality.\n\n"
        )
    else:
        ans = (
            intro +
            f"Regarding your query on **'{user_query}'**:\n\n"
            "Islam encourages rational inquiry, clear evidence, and respectful discourse (Hikmah). The core message of Islam rests upon Tawhid—worshipping the Creator alone without intermediaries.\n\n"
        )

    if context_text:
        ans += f"{context_text}\n"

    ans += "\n*(System Note: Connect your GCP VM Ollama server by setting OLLAMA_HOST=http://YOUR_VM_IP:11434 for live DeepSeek-R1 inference)*"
    return ans
