import os
from typing import Callable


class MarkdownUtils:
    @staticmethod
    def plain(text: str) -> str:
        return text

    @staticmethod
    def bold(text: str) -> str:
        return f"**{text}**"

    @staticmethod
    def italic(text: str) -> str:
        return f"*{text}*"

    @staticmethod
    def header(text: str, level: int) -> str:
        return "#" * level + " " + text + "\n"

    @staticmethod
    def link(label: str, url: str) -> str:
        return f"[{label}]({url})"

    @staticmethod
    def inline_code(text: str) -> str:
        return f"`{text}`"

    @staticmethod
    def new_line() -> str:
        return "\n"

    @staticmethod
    def ordered_list(text: str, i: int) -> str:
        return f"{i}. {text}"

    @staticmethod
    def unordered_list(text: str) -> str:
        return f"* {text}"


class MarkdownHandler:
    def __init__(self):
        self.text_lines = ""

    def start(self):
        while True:
            cmd = input("Choose a formatter: ")
            if cmd in self.predefined_cmds():
                self.predefined_cmds()[cmd]()
                continue

            formatter = self.available_formatters().get(cmd, None)
            if formatter is None:
                print("Unknown formatting type or command")
                continue

            self.text_lines += self.handle_formatter(formatter)
            print(self.text_lines)

    def handle_formatter(self, formatter: Callable) -> str:
        if formatter == MarkdownUtils.header:
            while True:
                try:
                    level = int(input("- Level: "))
                    if 1 <= level <= 6:
                        break
                    raise ValueError
                except ValueError:
                    print("The level should be within the range of 1 to 6")
            text = input("- Text: ")
            return formatter(text, level)

        elif formatter == MarkdownUtils.link:
            label = input("- Label: ")
            url = input("- URL: ")
            return formatter(label, url)

        elif formatter in (MarkdownUtils.plain,
                           MarkdownUtils.bold,
                           MarkdownUtils.italic,
                           MarkdownUtils.inline_code):
            text = input("- Text: ")
            return formatter(text)

        elif formatter == MarkdownUtils.new_line:
            return formatter()
        elif formatter in [MarkdownUtils.ordered_list, MarkdownUtils.unordered_list]:
            while True:
                try:
                    num_rows = int(input("Number or rows: "))
                    if num_rows >= 1:
                        break
                    raise ValueError
                except ValueError:
                    print("The number of rows should be greater than zero")

            return "\n".join([
                formatter(input(f"Row #{i}: "))
                if formatter == MarkdownUtils.unordered_list
                else formatter(input(f"Row #{i}: "), i)
                for i in range(1, num_rows + 1)
            ]) + "\n"

        return ""

    def help(self):
        print("Available formatters: " + " ".join(self.available_formatters().keys()))
        print("Special commands: " + " ".join(self.predefined_cmds().keys()))

    def done(self):
        file_name = "output.md"
        if os.path.exists(file_name):
            os.remove(file_name)
        with open(file_name, "w") as f:
            f.write(self.text_lines)
        exit(1)

    def predefined_cmds(self) -> dict[str, Callable]:
        return {
            "!help": self.help,
            "!done": self.done
        }

    def available_formatters(self) -> dict[str, Callable]:
        return {
            "plain": MarkdownUtils.plain,
            "bold": MarkdownUtils.bold,
            "italic": MarkdownUtils.italic,
            "header": MarkdownUtils.header,
            "link": MarkdownUtils.link,
            "inline-code": MarkdownUtils.inline_code,
            "new-line": MarkdownUtils.new_line,
            "unordered-list": MarkdownUtils.unordered_list,
            "ordered-list": MarkdownUtils.ordered_list
        }


def main():
    MarkdownHandler().start()


if __name__ == "__main__":
    main()
