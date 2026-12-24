
import string

while True:
    filename = input("Fayl adini daxil edin: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
        break
    except FileNotFoundError:
        print("Belə fayl yoxdur")

lines = text.splitlines()
words = text.split()

clean_words = []

for word in words:
    word = word.lower().strip(string.punctuation + "«»“”")
    if word:
        clean_words.append(word)

print("Sətir sayı:", len(lines))
print("Söz sayı:", len(words))
print("Simvol sayı:", len(text))
print("Boşluqsuz simvol sayı:", len(text.replace(" ", "")))

if clean_words:
    longest = max(clean_words, key=len)
    most_common = max(set(clean_words), key=clean_words.count)

    print("Ən uzun söz:", longest)
    print("Ən çox təkrarlanan söz:", most_common)

