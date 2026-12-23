import os

TEXT = '3:07 a.m., left ear, warm side of your pillow: five-star room service, and you slapped the waiter.'

print(TEXT)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(TEXT)
