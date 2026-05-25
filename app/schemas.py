from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from .llm import agent
from database.queries import save_chat, save_topic, get_active_topic


app = FastAPI()


@app.post("/agent")
async def agent_api(request: Request):

    data = await request.json()
    message = data["prompt"]
    user_id = 1

    if message.startswith("[START_TOPIC]"):
        topic = message.replace("[START_TOPIC]", "").strip()
        save_topic(user_id, topic)
        message = f"mulai belajar topik {topic}"

    elif message.startswith("[CONTINUE_TOPIC]"):
        topic = get_active_topic(user_id)
        message = f"lanjutkan belajar topik {topic}" if topic else "belum ada topik"

    elif message.startswith("[SHOW_PROGRESS]"):
        message = "tampilkan progress belajar saya dengan statistik pemahaman saja"

    save_chat(user_id, "user", message)

    mode, stream = agent(message, user_id)

    def generate():
        yield f"[MODE]: {mode}\n\n"

        full_response = ""

        try:
            for token in stream:
                full_response += token
                yield token

        except Exception:
            yield "\n[STREAM ERROR] connection lost"

        save_chat(user_id, "assistant", full_response)

    return StreamingResponse(generate(), media_type="text/plain")