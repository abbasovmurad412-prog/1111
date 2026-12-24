
import json
import os

filename = "shopping.json"

if os.path.exists(filename):
    with open(filename, "r", encoding="utf-8") as file:
        shopping = json.load(file)
else:
    shopping = []

def save():
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(shopping, file, ensure_ascii=False, indent=2)

while True:
    print("\n1. Məhsul əlavə et")
    print("2. Alındı kimi işarələ")
    print("3. Siyahını göstər")
    print("4. Alınmayanların ümumi məbləği")
    print("5. Alınmış məhsulları sil")
    print("6. Çıxış")

    choice = input("Seçim: ")

    if choice == "1":
        name = input("Məhsulun adı: ")

        try:
            amount = float(input("Miqdar: "))
            price = float(input("Qiymət: "))

            shopping.append({
                "ad": name,
                "miqdar": amount,
                "qiymət": price,
                "alınıb": False
            })

            save()
            print("Məhsul əlavə edildi")

        except ValueError:
            print("Rəqəm daxil edin")

    elif choice == "2":
        name = input("Məhsulun adı: ")

        found = False

        for item in shopping:
            if item["ad"].lower() == name.lower():
                item["alınıb"] = True
                found = True
                break

        if found:
            save()
            print("Məhsul alındı")
        else:
            print("Məhsul tapılmadı")

    elif choice == "3":
        for item in shopping:
            mark = "✓" if item["alınıb"] else " "
            print(f"{mark} {item['ad']} - {item['miqdar']} x {item['qiymət']}")

    elif choice == "4":
        total = 0

        for item in shopping:
            if not item["alınıb"]:
                total += item["miqdar"] * item["qiymət"]

        print("Ümumi məbləğ:", round(total, 2))

    elif choice == "5":
        shopping = [item for item in shopping if not item["alınıb"]]
        save()
        print("Alınmış məhsullar silindi")

    elif choice == "6":
        break

    else:
        print("Yanlış seçim")
