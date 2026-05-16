import os
files=os.listdir("videos")
for file in files:
    print(f"Working on {file}")
    os.system(f'ffmpeg -i "videos/{file}" "audios/{file.split(sep='.')[0]}.mp3"')
