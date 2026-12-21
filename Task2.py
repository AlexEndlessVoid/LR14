import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Запись текста в выбранный файл")
    parser.add_argument("text", help="текст для записи")
    parser.add_argument(
        "-f", "--file", type=Path, default=Path("Task1_output.txt"),
        help="имя файла (по умолчанию %(default)s)",
    )
    args = parser.parse_args()

    try:
        args.file.write_text(args.text, encoding="utf-8")
    except OSError as error:
        parser.error(f"Ошибка записи файла: {error}")


if __name__ == "__main__":
    main()
