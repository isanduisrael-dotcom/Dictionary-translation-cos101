# igbo_translations.py
# Interactive English -> Igbo translator

igbo_dict = {
    "sun": "anyanwụ",
    "moon": "ọnwa",
    "tree": "osisi",
    "fire": "ọkụ",
    "dog": "nkịta",
    "cat": "nwamba",
    "fish": "azụ",
    "bird": "nnụnụ",
    "goat": "ewu",
    "head": "isi",
    "hand": "aka",
    "eye": "anya",
    "big": "ukwu",
    "small": "obere",
    "one": "otu",
    "two": "abụọ",
    "three": "atọ",
    "eat": "rie",
    "come": "bia",
    "go": "gawa"
}


def show_available_words():
    """Display all English words that have an Igbo translation."""
    print("Available words:")
    for word in igbo_dict:
        print(f"  - {word}")


def get_igbo(word):
    """Return the Igbo translation of an English word, or None if not found."""
    return igbo_dict.get(word.strip().lower())


def main():
    print("=== English to Igbo Translator ===\n")
    show_available_words()
    print("\nType a word from the list to see its Igbo translation.")
    print("Type 'quit' to exit.\n")

    while True:
        word = input("Enter a word: ").strip()

        if word.lower() == "quit":
            print("Goodbye!")
            break

        if not word:
            continue

        translation = get_igbo(word)
        if translation:
            print(f"'{word}' in Igbo is: {translation}\n")
        else:
            print(f"Sorry, '{word}' is not in the dictionary. Try one from the list.\n")


if __name__ == "__main__":
    main()
