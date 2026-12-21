import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Проверка текста перед записью")
    parser.add_argument("text", nargs="?", help="текст для записи")
    parser.add_argument(
        "-f", "--file", type=Path, default=Path("Task1_output.txt"),
        help="имя файла (по умолчанию %(default)s)",
    )
    args = parser.parse_args()

    if not args.text or not args.text.strip():
        parser.error("Укажите непустой текст для записи.")

    try:
        args.file.write_text(args.text, encoding="utf-8")
    except OSError as error:
        parser.error(f"Ошибка записи файла: {error}")


if __name__ == "__main__":
    main()
