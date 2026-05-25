from openai import OpenAI
import os
from .config import planner_prompt, teach_prompt, quiz_prompt, evaluate_prompt
from database.queries import get_chat_history, get_active_topic


API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "meta-llama/llama-3.1-8b-instruct"


def call_llm(system_prompt, messages):
    client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

    res = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": system_prompt}] + messages,
        stream=False
    )

    return res.choices[0].message.content


def call_llm_stream(messages):
    client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

    res = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True
    )

    for chunk in res:
        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content


def build_messages(system_prompt, user_prompt, user_id):
    history = get_chat_history(user_id)

    messages = [{"role": "system", "content": system_prompt}]

    for role, msg in history:
        messages.append({"role": role, "content": msg})

    messages.append({"role": "user", "content": user_prompt})

    return messages


def agent(user_prompt, user_id=1):

    active_topic = get_active_topic(user_id) or "BELUM ADA TOPIK"

    enriched_prompt = f"""
TOPIC AKTIF: {active_topic}
USER INPUT: {user_prompt}
"""

    mode = call_llm(
        planner_prompt(),
        [{"role": "user", "content": enriched_prompt}]
    ).strip().lower().split()[0]

    if mode not in ["teach", "quiz", "evaluate"]:
        mode = "teach"

    if mode == "teach":
        system = teach_prompt()
    elif mode == "quiz":
        system = quiz_prompt()
    else:
        system = evaluate_prompt()

    messages = build_messages(system, user_prompt, user_id)

    return mode, call_llm_stream(messages)