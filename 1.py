import json

book_data = {
    "title": "کتاب من ",
    "author": "نویسنده",
    "year": "2024"
}

print(book_data)

with open("book_data", "w", encoding="utf-8")as f:
    json.dump(book_data, f, ensure_ascii=False, indent=4)
print("فایل ذخیره شد !")
try:
    with open("missing_file.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        print(data)
except FileNotFoundError:
    print("فایل پیدا نشد! لطفاً اول فایل رو بسازید.")

