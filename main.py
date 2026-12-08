"""Text File Analyzer - menu-driven mini project."""
import os
import shutil
from datetime import datetime

import analyzer_utils as util


class EmptyFileError(Exception):
    """Raised when the chosen file has no content."""


class TextAnalyzer:
    def __init__(self, filename):
        self.filename = filename
        self.text = self.read_file(filename)

    @staticmethod
    def read_file(filename):
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()
        if not text.strip():
            raise EmptyFileError("The file is empty.")
        return text

    def display(self):
        print(self.text)

    def backup(self, backup_name):
        if os.path.abspath(backup_name) == os.path.abspath(self.filename):
            raise ValueError("Backup name must differ from the original file.")
        shutil.copy(self.filename, backup_name)

    def statistics(self):
        return {
            "Lines": util.count_lines(self.text),
            "Words": util.count_words(self.text),
            "Characters": util.count_characters(self.text),
        }

    def save_report(self):
        now = datetime.now()
        report_name = "report_" + now.strftime("%Y%m%d_%H%M%S") + ".txt"
        freq = util.word_frequency(self.text)
        lines = ["TEXT FILE ANALYZER REPORT",
                 "Generated: " + now.strftime("%Y-%m-%d %H:%M:%S"),
                 "File: " + self.filename, "", "Statistics"]
        for key, value in self.statistics().items():
            lines.append(f"  {key:<11}: {value}")
        lines += ["", "Unique words: " + ", ".join(util.unique_words(self.text)),
                  "", "Word frequency"]
        for word in sorted(freq):
            lines.append(f"  {word}: {freq[word]}")
        lines += ["", "Top 5 words"]
        for word, count in util.top_words(freq):
            lines.append(f"  {word}: {count}")
        emails = util.extract_emails(self.text)
        lines += ["", "Email IDs", *(["  " + e for e in emails] or ["  None found"])]
        with open(report_name, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        return report_name


MENU = """
===== TEXT FILE ANALYZER =====
1. Display file
2. Backup file
3. File statistics
4. Unique words
5. Word frequency
6. Search a word
7. Extract email IDs
8. Save report
0. Exit"""


def load_analyzer():
    """Keep asking until a valid, non-empty file is given (or user quits)."""
    while True:
        name = input("Enter file name (or q to quit): ").strip()
        if name.lower() == "q":
            return None
        try:
            return TextAnalyzer(name)
        except FileNotFoundError:
            print(f"Error: file '{name}' was not found.")
        except EmptyFileError:
            print("Error: the file is empty.")
        except (IsADirectoryError, PermissionError, UnicodeDecodeError) as err:
            print("Error: cannot read this file:", err)


def main():
    analyzer = load_analyzer()
    if analyzer is None:
        print("Goodbye!")
        return
    while True:
        print(MENU)
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            analyzer.display()
        elif choice == "2":
            name = input("Enter backup file name: ").strip()
            try:
                analyzer.backup(name)
                print(f"Backup saved as '{name}'.")
            except (ValueError, OSError) as err:
                print("Error:", err)
        elif choice == "3":
            for key, value in analyzer.statistics().items():
                print(f"{key:<10}: {value}")
        elif choice == "4":
            print(", ".join(util.unique_words(analyzer.text)))
        elif choice == "5":
            freq = util.word_frequency(analyzer.text)
            for word in sorted(freq):
                print(f"{word}: {freq[word]}")
            print("\nTop 5 words:")
            for word, count in util.top_words(freq):
                print(f"{word}: {count}")
        elif choice == "6":
            word, count = util.search_word(analyzer.text, input("Enter word: "))
            print(f"'{word}' occurs {count} time{'s' if count != 1 else ''}.")
        elif choice == "7":
            emails = util.extract_emails(analyzer.text)
            print("\n".join(emails) if emails else "No email IDs found.")
        elif choice == "8":
            try:
                print(f"Report saved as '{analyzer.save_report()}'.")
            except OSError as err:
                print("Error saving report:", err)
        else:
            print("Invalid choice. Please enter a number from 0 to 8.")


if __name__ == "__main__":
    main()
