import requests
import os
import json
import pandas as pd
import numpy as np
import joblib

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })
    return r.json()['embeddings']

def process_chunks():
    jsons=os.listdir("chunks")
    chunk_id = 0
    my_dicts = []
    for js in jsons:
        print(f"Working on {js}")
        with open(f"chunks/{js}", 'r') as f:
            data = json.load(f)
        embeddings = create_embedding([c['text'] for c in data['chunks']])
        for i,chunk in enumerate(data['chunks']):
            chunk['chunk_id']=chunk_id
            chunk['embedding']=embeddings[i]
            chunk_id += 1
            my_dicts.append(chunk)
    df = pd.DataFrame.from_records(my_dicts)
    joblib.dump(df, 'embeddings.joblib')

# if __name__ == "__main__":
#     process_chunks()