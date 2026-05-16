import whisper
import os
import json
model = whisper.load_model("tiny.en")
files=os.listdir("audios")
for file in files:
    print(f"Working on {file}")
    result = model.transcribe(audio=f"audios/{file}",
                            fp16=False,
                            language='en',
                            task='transcribe')
    with open(f'transcripts/{file.split(sep='.')[0]}.json', 'w') as f:
        json.dump(result, f)
