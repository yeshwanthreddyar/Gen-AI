import re
import emoji
import contractions

from textblob import TextBlob
from langchain_community.document_loaders import TextLoader


class TextCleaner:

    def __init__(self, text):
        self.text = text

    def lower_case(self):
        self.text = self.text.lower()

    def remove_extra_spaces(self):
        self.text = re.sub(r"\s+", " ", self.text).strip()
        print("Extra spaces removed.")

    def remove_special_characters(self):
        self.text = re.sub(r"[^a-zA-Z0-9\s]", "", self.text)
        print("Special characters removed.")

    def remove_urls(self):
        self.text = re.sub(
            r"https?://\S+|www\.\S+",
            "",
            self.text,
            flags=re.IGNORECASE
        )

    def remove_html_tags(self):
        self.text = re.sub(r"<[^>]*>", "", self.text)
        print("HTML tags removed.")

    def remove_duplicate_sentences(self):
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

            normalized = re.sub(r"\s+", " ", sentence).casefold()
            normalized = re.sub(r"[.!?]+$", "", normalized).strip()

            if normalized not in seen:
                seen.add(normalized)
                unique_sentences.append(sentence)

        self.text = " ".join(unique_sentences)
        print("Duplicate sentences removed.")

    def remove_emojis(self):
        print("\n--- 7. Removing Emojis ---")
        self.text = emoji.replace_emoji(self.text, replace="")
        print("Emojis removed.")

    def expand_contractions(self):
        print("\n--- 8. Expanding Contractions ---")
        self.text = contractions.fix(self.text)
        print("Contractions expanded.")

    def correct_words(self):
        print("\n--- 9. Correcting Spelling Mistakes ---")
        self.text = str(TextBlob(self.text).correct())
        print("Spelling correction completed.")

    def lemmatize(self):

        print("\n--- 11. Lemmatization ---")
        choice = self.choose_method(("NLTK", "spaCy"))

        if choice == 1:
            from nltk.stem import WordNetLemmatizer

            tokens = self.text.split()
            lemmatizer = WordNetLemmatizer()
            self.text = " ".join(
                lemmatizer.lemmatize(token, pos="v") for token in tokens
            )

        else:
            import spacy

            nlp = spacy.load("en_core_web_sm")
            tokens = nlp(self.text.lower())
            self.text = " ".join(token.lemma_ for token in tokens)

        print("Lemmatization completed.")

    # Tokenize and stem using the selected stemmer
    def stem(self):

        print("\n--- 12. Stemming ---")
        choice = self.choose_method(
            ("PorterStemmer", "SnowballStemmer", "LancasterStemmer")
        )

        from nltk.stem import PorterStemmer, SnowballStemmer, LancasterStemmer

        if choice == 1:
            stemmer = PorterStemmer()
        elif choice == 2:
            stemmer = SnowballStemmer("english")
        else:
            stemmer = LancasterStemmer()

        tokens = self.text.split()
        self.text = " ".join(stemmer.stem(token) for token in tokens)
        print("Stemming completed.")

    # Ask the user to select a method from a submenu
    def choose_method(self, options):

        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")

        choices = {str(number): number for number in range(1, len(options) + 1)}

        while True:
            choice = input(f"\nEnter your choice (1-{len(options)}): ").strip()

            if choice in choices:
                return choices[choice]

            print(f"Invalid choice! Please select between 1 and {len(options)}.")

    def lemmatize_or_stem(self):

        choice = self.choose_method(("Lemmatization", "Stemming"))

        if choice == 1:
            self.lemmatize()
        else:
            self.stem()

    def display_text(self):
        print(self.text)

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

    def perform_all_methods(self):

        all_steps = [
            ("Removing HTML Tags", self.remove_html_tags),
            ("Removing URLs", self.remove_urls),
            ("Lowercase Conversion", self.lower_case),
            ("Expanding Contractions", self.expand_contractions),
            ("Removing Emojis", self.remove_emojis),
            ("Correcting Spelling Mistakes", self.correct_words),
            ("Removing Special Characters",
             self.remove_special_characters),
            ("Removing Extra Spaces", self.remove_extra_spaces),
            ("Removing Duplicate Sentences",
             self.remove_duplicate_sentences),
            ("Tokenization and Lemmatization/Stemming",
             self.lemmatize_or_stem)
        ]


        for heading, method in all_steps:
            self.ask_user(heading, method)

        self.display_text()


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
            print("11. Lemmatization")
            print("12. Stemming")
            print("13. Exit")

            choice = input("\nEnter your choice (1-13): ").strip()

            if not choice.isdigit():
                print("Invalid input! Enter a number from 1 to 13.")
                continue

            choice = int(choice)

            if choice in cleaning_steps:
                heading, method = cleaning_steps[choice]
                self.ask_user(heading, method)

            elif choice == 10:
                self.perform_all_methods()

            elif choice == 11:
                self.lemmatize()
                self.display_text()

            elif choice == 12:
                self.stem()
                self.display_text()

            elif choice == 13:
                print("\nExiting Text Cleaning Application...")
                print("Final document text:")
                self.display_text()
                print("Thank you for using Text Cleaner!")
                break

            else:
                print("Invalid choice! Please select between 1 and 13.")


if __name__ == "__main__":

    try:
        tloader = TextLoader("note.txt", encoding="utf-8")
        data = tloader.load()

        if not data:
            raise ValueError("The document contains no loaded content.")
        user_input = data[0].page_content

        print("\nDocument loaded successfully!")
        print(f"Source: {data[0].metadata.get('source', 'note.txt')}")
        cleaner = TextCleaner(user_input)
        cleaner.run()

    except FileNotFoundError:
        print("\nError: note.txt was not found.")
        print("Place note.txt in the same folder as this Python file.")

    except UnicodeDecodeError:
        print("\nError: Could not read the document using UTF-8 encoding.")

    except Exception as error:
        print(f"\nAn unexpected error occurred: {error}")
