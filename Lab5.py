import re
import csv


def main():
    with open("task1_en.txt", encoding="utf-8") as ts1:
        text1 = ts1.read()

    capital_words = re.findall(r"\b[A-Z][A-Za-z-]*", text1)
    words_before_colon = re.findall(r"\b([A-Za-z-]+)\s*:", text1)

    print(capital_words)
    print(words_before_colon)

    with open("task2.html", encoding="utf-8") as ts1:
        text2 = ts1.read()

    tag_names = re.findall(r"</\s*([a-zA-Z]+)[^>]*>", text2)
    unique_tags = sorted(set(tag_names))

    for tag in unique_tags:
        print(f"</{tag}>")

    with open("task3.txt", encoding="utf-8") as ts3:
        text3 = ts3.read()

    emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text3)
    dates = re.findall(r"\d{4}-\d{2}-\d{2}", text3)
    websites = re.findall(r"https?://[^\s]+", text3)
    ids = re.findall(r"\b\d{1,2}\b", text3)
    lastnames = re.findall(r"\b[A-Z][a-zA-Z]+\b", text3)

    n = min(len(ids), len(lastnames), len(emails), len(dates), len(websites))

    with open("result_task3.csv", "w", encoding="utf-8", newline="") as ts3:
        writer = csv.writer(ts3, delimiter=";")
        for i in range(n):
            writer.writerow([ids[i], lastnames[i], emails[i], dates[i], websites[i]])


if __name__ == "__main__":
    main()
    