
from datetime import datetime
import os

while True:
    print("\n1. Yeni qeyd")
    print("2. Bütün qeydləri göstər")
    print("3. Sözə görə axtar")
    print("4. Çıxış")

    choice = input("Seçim: ")

    if choice == "1":
        note = input("Bu gün nə etdiniz? ")

        now = datetime.now()
        date = now.strftime("%d.%m.%Y %H:%M")

        with open("diary.txt", "a", encoding="utf-8") as file:
            file.write(f"[{date}] {note}\n")

        print("Qeyd əlavə edildi")

    elif choice == "2":
        if os.path.exists("diary.txt"):
            with open("diary.txt", "r", encoding="utf-8") as file:
                print(file.read())
        else:
            print("Hələ qeyd yoxdur")

    elif choice == "3":
        word = input("Axtarılan söz: ").lower()

        if os.path.exists("diary.txt"):
            with open("diary.txt", "r", encoding="utf-8") as file:
                for line in file:
                    if word in line.lower():
                        print(line, end="")
        else:
            print("Hələ qeyd yoxdur")

    elif choice == "4":
        print("Proqram bağlandı")
        break

    else:
        print("Belə seçim yoxdur")
