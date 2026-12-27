import argparse

parser = argparse.ArgumentParser()
parser.add_argument("text", nargs="?", help="Текст для записи")
parser.add_argument("-f", "--file", default="Task1_output.txt", help="Имя файла")
parser.add_argument("-r", "--read", action="store_true", help="Прочитать файл")
parser.add_argument(
    "-c", "--count", action="store_true", help="Посчитать слова и строки"
)
args = parser.parse_args()

if args.read or args.count:
    with open(args.file, "r", encoding="utf-8") as file:
        text = file.read()
    if args.read:
        print(text)
    if args.count:
        print("Слов:", len(text.split()))
        print("Строк:", len(text.splitlines()))
elif not args.text:
    parser.error("Введите текст для записи")
else:
    with open(args.file, "w", encoding="utf-8") as file:
        file.write(args.text)
