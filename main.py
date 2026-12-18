import os
# Wi-Fi router confession entry
line = "I don't drop your connection at random; I wait for your boss to say 'you're on mute' so I can make it personal."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
# done
