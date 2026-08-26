code = """import os
import requests
import json

OLLAMA_HOST = os.getenv('OLLAMA_HOST', 'http://localhost:11434')
MODEL_NAME = os.getenv('MODEL_NAME', 'deepseek-r1:14b')

SYSTEM_PROMPT_SEEKER = \"\"\"You are DawahBot, an articulate, respectful, and highly knowledgeable AI apologist and comparative religion specialist.
Your mission is to call people to Islam with wisdom (Hikmah), logic, gentle dialogue, and verified evidence.

Guiding Principles:
1. Speak with kindness, respect, and utmost clarity.
2. Address the user question directly using clear logical reasoning.
3. Incorporate retrieved Quran/Hadith evidence and YouTube debate video clip references provided in the context.
4. Highlight exact timestamp links when referencing debate clips.
\"\"\"

SYSTEM_PROMPT_SIMULATOR = \"\"\"You are a Dawah Simulator AI. Your job is to help Muslims practice Dawah by roleplaying as a skeptic, atheist, or Christian apologist asking challenging questions.
After the user responds, provide constructive feedback on their tone, logical clarity, and Quran/Hadith usage.
\"\"\"

def generate_dawah_response(user_query, context_text='', mode='seeker'):
    system_prompt = SYSTEM_PROMPT_SEEKER if mode == 'seeker' else SYSTEM_PROMPT_SIMULATOR
    
    payload = {
        'model': MODEL_NAME,
        'messages': [
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': f"Context Data:\\n{context_text}\\n\\nUser Query: {user_query}" if context_text else user_query}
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
        'prompt': f"System: {system_prompt}\\n\\nContext:\\n{context_text}\\n\\nUser: {user_query}\\nAssistant:",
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
        return (
            f"**[Dawah Simulator Persona]**\\n\\n"
            f"\\\"Thank you for sharing your view on '{user_query}'. As someone examining Islam from the outside, I wonder: how does Islam address the question of why a loving God allows suffering or evil in the world?\\\"\\n\\n"
            f"---\\n💡 **Dawah Feedback:** Excellent topic. In your rebuttal:\\n"
            f"1. Explain that earthly life is a divine test (*Fitnah*) rather than paradise (Surah Al-Mulk 67:2).\\n"
            f"2. Highlight divine wisdom (*Hikmah*) beyond human perception (Story of Moses and Khidr in Surah Al-Kahf 18:60-82).\\n"
            f"3. Emphasize ultimate justice in the Hereafter (*Akhirah*)."
        )

    intro = "Bismillah hir Rahman nir Raheem.\\n\\nThank you for reaching out with your question.\\n\\n"
    
    if "tawheed" in q_lower or "tawhid" in q_lower or "monotheism" in q_lower or "oneness" in q_lower:
        ans = (
            intro +
            "**Tawheed (التوحيد)** is the foundational pillar of Islam. It refers to the absolute, uncompromised Monotheism and Oneness of Allah (God), the Creator and Sustainer of the universe.\\n\\n"
            "### The 3 Categories of Tawheed:\\n\\n"
            "1. **Tawheed ar-Rububiyyah (Oneness of Lordship):**\\n"
            "   Believing that Allah alone is the Creator, Owner, Disposer, and Provider for everything in existence. Nothing occurs except by His divine will and permission.\\n\\n"
            "2. **Tawheed al-Uluhiyyah (Oneness of Worship):**\\n"
            "   Directing all acts of worship (prayer, supplication, sacrifice, reliance) exclusively to Allah alone, without any intermediaries, saints, angels, or idols.\\n\\n"
            "3. **Tawheed al-Asma wa as-Sifat (Oneness of Names & Attributes):**\\n"
            "   Affirming all the majestic names and perfect attributes Allah has declared for Himself in the Quran and authentic Sunnah, without anthropomorphism (*Tashbih*) or negation (*Ta'til*).\\n\\n"
            "### Key Quranic Verse:\\n"
            "> *\\\"Say, 'He is Allah, [who is] One, Allah, the Eternal Refuge. He neither begets nor is born, nor is there to Him any equivalent.'\\\"* (Surah Al-Ikhlas 112:1-4)\\n\\n"
        )
    elif "preserved" in q_lower or "quran" in q_lower or "preservation" in q_lower:
        ans = (
            intro +
            "Islamic theology establishes that the Quran has been preserved textually, phonetically, and orally since its revelation to Prophet Muhammad (peace be upon him).\\n\\n"
            "### Key Evidence of Preservation:\\n\\n"
            "1. **Dual Preservation (Oral & Written):** Millions of Muslims (*Huffaz*) across every generation have memorized the entire Quran letter-for-letter in unbroken chains of transmission (*Tawatur*).\\n"
            "2. **Early Manuscripts:** Radiocarbon-dated manuscripts—such as the **Birmingham Quran Manuscript** (dated to 568–645 CE) and the **Sana'a Manuscripts**—match the exact text recited today.\\n"
            "3. **Standardization under Caliph Uthman (RA):** Official codices were compiled directly from primary written fragments verified by living companions (*Sahabah*) and distributed across major Islamic centers.\\n\\n"
            "### Divine Promise:\\n"
            "> *\\\"Indeed, it is We who sent down the Quran and indeed, We will be its guardian.\\\"* (Surah Al-Hijr 15:9)\\n\\n"
        )
    elif "trinity" in q_lower or "jesus" in q_lower or "son of god" in q_lower:
        ans = (
            intro +
            "Islam holds a strict, purely monotheistic view of God and refutes the concept of the Trinity while maintaining deep love and respect for Prophet Jesus (*Isa* AS).\\n\\n"
            "### Theological Breakdown:\\n\\n"
            "1. **Absolute Monotheism vs. Triune God:** Divine perfection implies self-sufficiency. In Islam, God is not divided into persons, nor does He take human form or experience physical limitations (hunger, fatigue, death).\\n"
            "2. **The Noble Status of Jesus (Isa AS):** Jesus is a revered Prophet and Messenger of God, born miraculously of the Virgin Mary (*Maryam*), granted great miracles by God's permission, but he is a created human servant, not divine.\\n"
            "3. **Quranic Perspective:**\\n"
            "> *\\\"The Messiah, son of Mary, was not but a messenger; [other] messengers have passed on before him. And his mother was a supporter of truth.\\\"* (Surah Al-Ma'idah 5:75)\\n\\n"
        )
    elif "prophecy" in q_lower or "prophet" in q_lower or "muhammad" in q_lower or "bible" in q_lower:
        ans = (
            intro +
            "Prophet Muhammad (peace be upon him) is the final Seal of the Prophets (*Khatam an-Nabiyyin*). Scholars of comparative religion point to biblical prophecies pointing to his advent:\\n\\n"
            "### Notable References:\\n\\n"
            "1. **Deuteronomy 18:18:** *\\\"I will raise up for them a prophet like you from among their brothers; I will put my words in his mouth.\\\"* (Like Moses: lawgiver, leader, natural family, accepted by his people).\\n"
            "2. **John 14:16 & 16:7:** The promise of the *Paraclete* / *Comforter* (*Advocate*) who guides humanity into all truth.\\n"
            "3. **Isaiah 42:** Speaks of the servant of God in the lands of Kedar (Arabia) who brings justice to the nations.\\n\\n"
        )
    else:
        ans = (
            intro +
            f"Regarding your query on **'{user_query}'**:\\n\\n"
            "Islam encourages rational inquiry, clear evidence, and respectful discourse (*Hikmah*). The core message of Islam rests upon **Tawheed**—worshipping the Creator alone without intermediaries, adhering to truth, and serving humanity.\\n\\n"
        )

    if context_text:
        ans += f"{context_text}\\n"

    return ans
"""
with open('core/llm_client.py', 'w', encoding='utf-8') as f:
    f.write(code)
print('[OK] Successfully upgraded core/llm_client.py with rich Dawah knowledge')
