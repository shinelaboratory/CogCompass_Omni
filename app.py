import os
from pathlib import Path
import streamlit as st
from services.storage import list_media, retrieve, MAX_BYTES
from services.inference import stream_answer

st.set_page_config(page_title='CogCompass',layout='wide')
st.title('CogCompass')
if 'history' not in st.session_state: st.session_state.history=[]
if 'keys' not in st.session_state: st.session_state.keys=[]
with st.sidebar:
    system=st.text_area('System prompt',Path('prompts/system.txt').read_text(),height=180)
    context=st.text_area('Additional context')
    bucket=os.getenv('S3_BUCKET','')
    prefix=os.getenv('S3_PREFIX','')
    if bucket and st.button('Browse S3'):
        try: st.session_state.keys=list_media(bucket,prefix)
        except Exception: st.error('S3 listing failed. Check IAM permissions and configuration.')
    selected=st.multiselect('S3 media',st.session_state.keys)
    uploads=st.file_uploader('Upload media',type=['mp4','wav','mp3'],accept_multiple_files=True)
    temperature=st.slider('Temperature',0.0,1.0,0.2)
    max_tokens=st.slider('Max output tokens',128,2048,512)
    if st.button('Clear chat'): st.session_state.history=[]; st.rerun()
    st.caption('Selected media is sent again on each question. Change media only when starting a new conversation.')
for message in st.session_state.history:
    with st.chat_message(message['role']): st.markdown(message['content'])
if question:=st.chat_input('Ask about your selected media'):
    with st.chat_message('user'): st.markdown(question)
    with st.chat_message('assistant'):
        try:
            with st.spinner('Retrieving media and preparing request...'):
                media=[]
                remaining=MAX_BYTES
                for file in uploads:
                    if file.size>remaining: raise ValueError('Combined media exceeds byte budget')
                    media.append((file.name,file.getvalue())); remaining-=file.size
                for key in selected:
                    item=retrieve(bucket,key,remaining); media.append(item); remaining-=len(item[1])
            answer=st.write_stream(stream_answer(system,st.session_state.history,context,question,media,temperature,max_tokens))
            st.session_state.history.extend([{'role':'user','content':question},{'role':'assistant','content':answer}])
        except ValueError as exc: st.error(str(exc))
        except Exception as e : st.exception(e)
