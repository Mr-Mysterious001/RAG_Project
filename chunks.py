import whisper
import os
import json
files=os.listdir("transcripts")
for i,file in enumerate(files):
    chunks=[]
    print(f"Working on {file}")
    with open(f'transcripts/{file}', 'r') as f:
        result = json.load(f)
    for segment in result['segments']:
        chunks.append({"title":file.split(sep=':')[1],"number":i,"start":segment['start'],"end":segment['end'],"text":segment['text']})
    chunking={"chunks":chunks, "text":result['text']}
    with open(f"chunks/output_{file.split(sep=':')[1].split(sep='.')[0]}.json", 'w') as f2:
        json.dump(chunking, f2)