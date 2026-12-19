import os
import re

INPUT_FILE = "subtitles_russian.txt"
OUTPUT_FILE = "wheatley_lines.txt"

if not os.path.exists(INPUT_FILE):
    print(f"Ошибка: файл '{INPUT_FILE}' не найден в текущей папке.")
    print("Скопируйте его из папки игры: Portal 2/portal2/resource/subtitles_russian.txt")
    exit(1)

with open(INPUT_FILE, "r", encoding="utf-16-le", errors="ignore") as f:
    text = f.read()

pattern = r'"(sphere03\.[^"]+)"\s+"([^"]+)"'
matches = re.findall(pattern, text)

# На случай, если файл сохранен в UTF-8, а не в оригинальном UTF-16
if not matches:
    with open(INPUT_FILE, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    matches = re.findall(pattern, text)

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    for key, line in matches:
        clean_line = re.sub(r"<[^>]+>", "", line).replace("Уитли: ", "").strip()
        out.write(f"{key} | {clean_line}\n")

print(f"Готово! Найдено и сохранено реплик: {len(matches)} -> {OUTPUT_FILE}")
