import argparse

parser = argparse.ArgumentParser()
parser.add_argument("text", help="Текст для записи")
args = parser.parse_args()

with open("Task1_output.txt", "w", encoding="utf-8") as file:
    file.write(args.text)
