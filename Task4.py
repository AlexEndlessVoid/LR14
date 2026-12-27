import argparse

parser = argparse.ArgumentParser()
parser.add_argument("text", nargs="?", help="Текст для записи")
parser.add_argument("-f", "--file", default="Task1_output.txt", help="Имя файла")
parser.add_argument("-r", "--read", action="store_true", help="Прочитать файл")
args = parser.parse_args()

if args.read:
    with open(args.file, "r", encoding="utf-8") as file:
        text = file.read()
    print(text, end="")
elif not args.text:
    parser.error("Введите текст для записи")
else:
    with open(args.file, "w", encoding="utf-8") as file:
        file.write(args.text)asd
