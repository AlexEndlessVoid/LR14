import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Запись и чтение файла")
    parser.add_argument("text", nargs="?", help="текст для записи")
    parser.add_argument(
        "-f", "--file", type=Path, default=Path("Task1_output.txt"),
        help="имя файла (по умолчанию %(default)s)",
    )
    parser.add_argument("-r", "--read", action="store_true", help="вывести текст файла")
    args = parser.parse_args()

    if args.read:
        if args.text is not None:
            parser.error("В режиме чтения не указывайте текст для записи.")
        try:
            content = args.file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            parser.error(f"Ошибка чтения файла: {error}")
        print(content, end="")
        return

    if not args.text or not args.text.strip():
        parser.error("Укажите непустой текст для записи.")

    try:
        args.file.write_text(args.text, encoding="utf-8")
    except OSError as error:
        parser.error(f"Ошибка записи файла: {error}")


if __name__ == "__main__":
    main()
