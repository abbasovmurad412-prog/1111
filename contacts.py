
import json
import os

filename = "contacts.json"

if os.path.exists(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            contacts = json.load(file)
    except json.JSONDecodeError:
        print("Fayl korlanıb, boş siyahı ilə başlanır")
        contacts = {}
else:
    contacts = {}

def save_contacts():
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=2)

while True:
    print("\n1. Kontaktları göstər")
    print("2. Əlavə et")
    print("3. Sil")
    print("4. Axtar")
    print("5. Çıxış")

    choice = input("Seçim: ")

    if choice == "1":
        for name, phone in contacts.items():
            print(name, ":", phone)

    elif choice == "2":
        name = input("Ad: ")
        phone = input("Telefon: ")

        contacts[name] = phone
        save_contacts()
        print("Kontakt əlavə edildi")

    elif choice == "3":
        name = input("Silinəcək ad: ")

        if name in contacts:
            del contacts[name]
            save_contacts()
            print("Kontakt silindi")
        else:
            print("Kontakt tapılmadı")

    elif choice == "4":
        name = input("Axtarılan ad: ")

        if name in contacts:
            print(name, ":", contacts[name])
        else:
            print("Kontakt tapılmadı")

    elif choice == "5":
        break

    else:
        print("Yanlış seçim")
