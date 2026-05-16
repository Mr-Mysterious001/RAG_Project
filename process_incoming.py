import read_chunks as rc
import joblib
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import pandas as pd

df = joblib.load('embeddings.joblib')
incoming_query = input("Enter your query: ")
question_embedding = rc.create_embedding([incoming_query])[0]
max_indx = cosine_similarity([question_embedding], np.vstack(df['embedding'])).flatten().argsort()[::-1][:3]
new_df=df.loc[max_indx]
for index, row in new_df.iterrows():
    print(index, f"Source: {row['title']}, Chunk ID: {row['chunk_id']}, Text: {row['text']}\n")