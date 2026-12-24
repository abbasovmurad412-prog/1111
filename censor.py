import re

with open("bad_words.txt", "r", encoding="utf-8") as file:
    bad_words = [line.strip() for line in file if line.strip()]

with open("message.txt", "r", encoding="utf-8") as file:
    text = file.read()

count = 0

for word in bad_words:
    pattern = r"(?<!\w)" + re.escape(word) + r"(?!\w)"

    text, replaced = re.subn(
        pattern,
        lambda match: "*" * len(match.group()),
        text,
        flags=re.IGNORECASE
    )

    count += replaced

with open("message_clean.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("Evez olunmaz sozlerin sayi:", count)