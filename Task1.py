import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Запись текста в Task1_output.txt")
    parser.add_argument("text", help="текст для записи")
    args = parser.parse_args()

    try:
        Path("Task1_output.txt").write_text(args.text, encoding="utf-8")
    except OSError as error:
        parser.error(f"Ошибка записи файла: {error}")


if __name__ == "__main__":
    main()
