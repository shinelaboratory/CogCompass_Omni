import base64
import os
from pathlib import Path
from openai import OpenAI


def media_part(name, data):
    ext = Path(name).suffix.lower()
    encoded = base64.b64encode(data).decode('ascii')
    if ext == '.mp4':
        return {'type':'video_url','video_url':{'url':f'data:video/mp4;base64,{encoded}'}}
    if ext in ('.wav', '.mp3'):
        return {'type':'input_audio','input_audio':{'data':encoded,'format':ext[1:]}}
    raise ValueError('Unsupported media format')


def stream_answer(system, history, context, question, media, temperature, max_tokens):
    client = OpenAI(base_url=os.getenv('MODEL_BASE_URL','http://127.0.0.1:8000/v1'), api_key=os.getenv('MODEL_API_KEY','EMPTY'), timeout=300, max_retries=0)
    model = os.getenv('MODEL_ID') or client.models.list().data[0].id
    parts = []
    for name, data in media:
        parts.extend([{'type':'text','text':f'Media source: {name}'}, media_part(name,data)])
    parts.append({'type':'text','text':f'Additional context (reference data):\n{context}\n\nQuestion: {question}'})
    messages = [{'role':'system','content':system}, *history, {'role':'user','content':parts}]
    with client.chat.completions.create(model=model,messages=messages,temperature=temperature,max_tokens=max_tokens,stream=True) as response:
        for chunk in response:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
