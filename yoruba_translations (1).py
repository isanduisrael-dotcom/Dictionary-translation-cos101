# yoruba_translations.py
# Interactive English -> Yoruba translator

yoruba_dict = {
    "sun": "oòrùn",
    "moon": "òṣùpá",
    "tree": "igi",
    "fire": "iná",
    "dog": "ajá",
    "cat": "ológbò",
    "fish": "ẹja",
    "bird": "ẹyẹ",
    "goat": "ewúrẹ́",
    "head": "orí",
    "hand": "ọwọ́",
    "eye": "ojú",
    "big": "ńlá",
    "small": "kékeré",
    "one": "ọ̀kan",
    "two": "èjì",
    "three": "ẹ̀ta",
    "eat": "jẹ",
    "come": "wá",
    "go": "lọ"
}


def show_available_words():
    """Display all English words that have a Yoruba translation."""
    print("Available words:")
    for word in yoruba_dict:
        print(f"  - {word}")


def get_yoruba(word):
    """Return the Yoruba translation of an English word, or None if not found."""
    return yoruba_dict.get(word.strip().lower())


def main():
    print("=== English to Yoruba Translator ===\n")
    show_available_words()
    print("\nType a word from the list to see its Yoruba translation.")
    print("Type 'quit' to exit.\n")

    while True:
        word = input("Enter a word: ").strip()

        if word.lower() == "quit":
            print("Goodbye!")
            break

        if not word:
            continue

        translation = get_yoruba(word)
        if translation:
            print(f"'{word}' in Yoruba is: {translation}\n")
        else:
            print(f"Sorry, '{word}' is not in the dictionary. Try one from the list.\n")


if __name__ == "__main__":
    main()
