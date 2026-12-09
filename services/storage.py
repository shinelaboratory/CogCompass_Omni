import os
from pathlib import Path
import boto3

MAX_BYTES = int(os.getenv('MAX_MEDIA_MB','50')) * 1024**2
EXTENSIONS = {'.mp4','.wav','.mp3'}

def list_media(bucket,prefix):
    client = boto3.client('s3')
    return [obj['Key'] for page in client.get_paginator('list_objects_v2').paginate(Bucket=bucket,Prefix=prefix) for obj in page.get('Contents',[]) if Path(obj['Key']).suffix.lower() in EXTENSIONS]

def retrieve(bucket,key,limit=MAX_BYTES):
    result = boto3.client('s3').get_object(Bucket=bucket,Key=key)
    body = result['Body']
    try:
        if result['ContentLength'] > limit:
            raise ValueError('Media exceeds remaining byte budget')
        data = body.read(limit+1)
        if len(data)>limit: raise ValueError('Media exceeds remaining byte budget')
        return key,data
    finally:
        body.close()
