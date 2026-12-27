import argparse

parser = argparse.ArgumentParser()
parser.add_argument("text", help="Текст для записи")
parser.add_argument("-f", "--file", default="Task1_output.txt", help="Имя файла")
args = parser.parse_args()

with open(args.file, "w", encoding="utf-8") as file:
    file.write(args.text)asd
