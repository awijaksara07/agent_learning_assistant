import requests

url = "http://127.0.0.1:8000/agent"


def execute(prompt):

    try:
        with requests.post(url, json={"prompt": prompt}, stream=True) as res:

            for chunk in res.iter_content(chunk_size=64, decode_unicode=True):
                if chunk:
                    print(chunk, end="", flush=True)

    except Exception as e:
        print("\n[STREAM ERROR]", e)