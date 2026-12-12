import re
import emoji
import contractions

from textblob import TextBlob
from langchain_community.document_loaders import TextLoader


class TextCleaner:

    def __init__(self, text):
        self.text = text

    # 1. Convert text into lowercase
    def lower_case(self):
        print("\n--- 1. Lowercase Conversion ---")
        self.text = self.text.lower()
        print("Lowercase conversion completed.")

    # 2. Remove extra white spaces
    def remove_extra_spaces(self):
        print("\n--- 2. Removing Extra Spaces ---")
        self.text = re.sub(r"\s+", " ", self.text).strip()
        print("Extra spaces removed.")

    # 3. Remove special characters
    def remove_special_characters(self):
        print("\n--- 3. Removing Special Characters ---")
        self.text = re.sub(r"[^a-zA-Z0-9\s]", "", self.text)
        print("Special characters removed.")

    # 4. Remove URLs
    def remove_urls(self):
        print("\n--- 4. Removing URLs ---")
        self.text = re.sub(
            r"https?://\S+|www\.\S+",
            "",
            self.text,
            flags=re.IGNORECASE
        )
        print("URLs removed.")

    # 5. Remove HTML tags
    def remove_html_tags(self):
        print("\n--- 5. Removing HTML Tags ---")
        self.text = re.sub(r"<[^>]*>", "", self.text)
        print("HTML tags removed.")

    # 6. Remove duplicate sentences
    def remove_duplicate_sentences(self):
        print("\n--- 6. Removing Duplicate Sentences ---")

        # Split at sentence-ending punctuation followed by whitespace,
        # and also at line breaks in text documents.
        sentences = re.split(
            r"(?<=[.!?])\s+|\r?\n+",
            self.text.strip()
        )

        unique_sentences = []
        seen = set()

        for sentence in sentences:
            sentence = sentence.strip()

            if not sentence:
                continue

            # Normalize only for comparison:
            # ignore case, repeated whitespace and ending punctuation.
            normalized = re.sub(r"\s+", " ", sentence).casefold()
            normalized = re.sub(r"[.!?]+$", "", normalized).strip()

            if normalized not in seen:
                seen.add(normalized)
                unique_sentences.append(sentence)

        self.text = " ".join(unique_sentences)
        print("Duplicate sentences removed.")

    # 7. Remove emojis
    def remove_emojis(self):
        print("\n--- 7. Removing Emojis ---")
        self.text = emoji.replace_emoji(self.text, replace="")
        print("Emojis removed.")

    # 8. Expand contractions
    def expand_contractions(self):
        print("\n--- 8. Expanding Contractions ---")
        self.text = contractions.fix(self.text)
        print("Contractions expanded.")

    # 9. Correct spelling mistakes
    def correct_words(self):
        print("\n--- 9. Correcting Spelling Mistakes ---")
        self.text = str(TextBlob(self.text).correct())
        print("Spelling correction completed.")

    # Display the current document text
    def display_text(self):
        print("\n========== CURRENT DOCUMENT TEXT ==========")
        print(self.text)
        print("===========================================")

    # Ask the user whether to perform a selected method
    def ask_user(self, heading, method):

        while True:
            choice = input(
                f"\nDo you want to perform '{heading}'? (yes/no): "
            ).strip().lower()

            if choice in ("yes", "y"):
                method()
                print("Status: Applied")
                self.display_text()
                return

            elif choice in ("no", "n"):
                print("Status: Skipped")
                return

            else:
                print("Invalid input! Please enter yes or no.")

    # Option 10: perform all nine methods, asking Yes/No for each
    def perform_all_methods(self):

        # This order protects URLs and HTML before special-character
        # removal, expands contractions before punctuation removal,
        # and removes duplicate sentences before punctuation is removed.
        all_steps = [
            ("Removing URLs", self.remove_urls),
            ("Removing HTML Tags", self.remove_html_tags),
            ("Removing Emojis", self.remove_emojis),
            ("Expanding Contractions", self.expand_contractions),
            ("Lowercase Conversion", self.lower_case),
            ("Removing Duplicate Sentences",
             self.remove_duplicate_sentences),
            ("Removing Special Characters",
             self.remove_special_characters),
            ("Removing Extra Spaces", self.remove_extra_spaces),
            ("Correcting Spelling Mistakes", self.correct_words)
        ]

        print("\n========== ALL CLEANING METHODS ==========")

        for heading, method in all_steps:
            self.ask_user(heading, method)

        print("\n========== ALL METHODS COMPLETED ==========")
        self.display_text()

    # Display the menu and handle the user's selection
    def run(self):

        cleaning_steps = {
            1: ("Lowercase Conversion", self.lower_case),
            2: ("Removing Extra Spaces", self.remove_extra_spaces),
            3: ("Removing Special Characters",
                self.remove_special_characters),
            4: ("Removing URLs", self.remove_urls),
            5: ("Removing HTML Tags", self.remove_html_tags),
            6: ("Removing Duplicate Sentences",
                self.remove_duplicate_sentences),
            7: ("Removing Emojis", self.remove_emojis),
            8: ("Expanding Contractions",
                self.expand_contractions),
            9: ("Correcting Spelling Mistakes", self.correct_words)
        }

        while True:
            print("\n========== TEXT CLEANING APPLICATION ==========")
            print("1. Lowercase Conversion")
            print("2. Remove Extra Spaces")
            print("3. Remove Special Characters")
            print("4. Remove URLs")
            print("5. Remove HTML Tags")
            print("6. Remove Duplicate Sentences")
            print("7. Remove Emojis")
            print("8. Expand Contractions")
            print("9. Correct Spelling Mistakes")
            print("10. Perform All Cleaning Methods")
            print("11. Exit")
            print("================================================")

            choice = input("\nEnter your choice (1-11): ").strip()

            if not choice.isdigit():
                print("Invalid input! Enter a number from 1 to 11.")
                continue

            choice = int(choice)

            if choice in cleaning_steps:
                heading, method = cleaning_steps[choice]
                self.ask_user(heading, method)

            elif choice == 10:
                self.perform_all_methods()

            elif choice == 11:
                print("\nExiting Text Cleaning Application...")
                print("Final document text:")
                self.display_text()
                print("Thank you for using Text Cleaner!")
                break

            else:
                print("Invalid choice! Please select between 1 and 11.")


# Main program
if __name__ == "__main__":

    print("========== TEXT CLEANING APPLICATION ==========")

    try:
        # Load the text document using LangChain TextLoader
        tloader = TextLoader("note.txt", encoding="utf-8")
        data = tloader.load()

        if not data:
            raise ValueError("The document contains no loaded content.")

        # Extract the document's text
        user_input = data[0].page_content

        print("\nDocument loaded successfully!")
        print(f"Source: {data[0].metadata.get('source', 'note.txt')}")

        # Pass the document text to the TextCleaner class
        cleaner = TextCleaner(user_input)

        # Start the menu-driven cleaning application
        cleaner.run()

    except FileNotFoundError:
        print("\nError: note.txt was not found.")
        print("Place note.txt in the same folder as this Python file.")

    except UnicodeDecodeError:
        print("\nError: Could not read the document using UTF-8 encoding.")

    except Exception as error:
        print(f"\nAn unexpected error occurred: {error}")
