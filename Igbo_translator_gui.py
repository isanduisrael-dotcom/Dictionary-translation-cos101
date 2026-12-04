import tkinter as tk

# English to Igbo dictionary
igbo_dict = {
    "hello": "Ndewo",
    "welcome": "Nnọọ",
    "good morning": "Ụtụtụ ọma",
    "good afternoon": "Ehihie ọma",
    "good evening": "Mgbede ọma",
    "good night": "Ka chi foo",
    "goodbye": "Ka ọ dị",
    "thank you": "Daalụ",
    "thank you very much": "Daalụ nke ukwuu",
    "please": "Biko",
    "sorry": "Ndo",
    "yes": "Ee",
    "no": "Mba",
    "how are you": "Kedu ka ị mere",
    "i am fine": "Adị m mma",
    "what is your name": "Kedu aha gị",
    "water": "Mmiri",
    "food": "Nri",
    "rice": "Osikapa",
    "yam": "Ji",
    "oil": "Mmanụ",
    "salt": "Nnu",
    "money": "Ego",
    "house": "Ụlọ",
    "school": "Ụlọ akwụkwọ",
    "book": "Akwụkwọ",
    "market": "Ahịa",
    "road": "Ụzọ",
    "car": "Ụgbọala",
    "mother": "Nne",
    "father": "Nna",
    "child": "Nwa",
    "children": "Ụmụaka",
    "man": "Nwoke",
    "woman": "Nwanyị",
    "boy": "Nwoke nta",
    "girl": "Nwa agbọghọ",
    "friend": "Enyi",
    "love": "Ịhụnanya",
    "beautiful": "Mara mma",
    "good": "Ọma",
    "bad": "Ọjọọ",
    "big": "Nnukwu",
    "small": "Obere",
    "today": "Taa",
    "tomorrow": "Echi",
    "yesterday": "Ụnyaahụ",
    "day": "Ụbọchị",
    "night": "Abalị",
    "sun": "Anyanwụ",
    "moon": "Ọnwa",
    "fire": "Ọkụ",
    "rain": "Mmiri ozuzo",
    "come": "Bịa",
    "go": "Gaa",
    "eat": "Rie",
    "drink": "Ṅụọ",
    "sit down": "Nọdụ ala",
    "stand up": "Bilie ọtọ",
    "listen": "Gee ntị",
    "learn": "Mụta",
    "god": "Chukwu",
    "king": "Eze",
    "land": "Ala",
    "heart": "Obi"
}

# Reverse dictionary: Igbo to English
reverse_dict = {
    value.lower(): key
    for key, value in igbo_dict.items()
}


def translate():
    word = entry.get().strip().lower()

    if not word:
        result_label.config(text="Please enter a word")
        return

    if direction.get() == "English to Igbo":
        result = igbo_dict.get(word, "Word not found")
    else:
        result = reverse_dict.get(word, "Word not found")

    result_label.config(text=result)


def clear():
    entry.delete(0, tk.END)
    result_label.config(text="")


# Create main window
window = tk.Tk()
window.title("Igbo Dictionary")
window.geometry("450x380")
window.configure(bg="lightblue")
window.resizable(False, False)

# Heading
heading = tk.Label(
    window,
    text="IGBO LANGUAGE DICTIONARY",
    font=("Arial", 17, "bold"),
    bg="lightblue"
)
heading.pack(pady=20)

# Translation direction
direction = tk.StringVar(value="English to Igbo")

tk.Label(
    window,
    text="Choose translation direction:",
    font=("Arial", 12),
    bg="lightblue"
).pack()

tk.OptionMenu(
    window,
    direction,
    "English to Igbo",
    "Igbo to English"
).pack(pady=8)

# Input label
tk.Label(
    window,
    text="Enter a word:",
    font=("Arial", 12),
    bg="lightblue"
).pack(pady=5)

# Input field
entry = tk.Entry(
    window,
    font=("Arial", 13),
    width=28
)
entry.pack(pady=8)

# Buttons
button_frame = tk.Frame(window, bg="lightblue")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Translate",
    font=("Arial", 12, "bold"),
    command=translate,
    bg="green",
    fg="white",
    width=12
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12, "bold"),
    command=clear,
    width=10
).pack(side=tk.LEFT, padx=5)

# Result heading
tk.Label(
    window,
    text="Translation:",
    font=("Arial", 12),
    bg="lightblue"
).pack(pady=10)

# Result display
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 17, "bold"),
    bg="lightblue",
    fg="darkgreen",
    wraplength=400
)
result_label.pack(pady=5)

# Enter key also translates
entry.bind("<Return>", lambda event: translate())

# Run application
window.mainloop()
