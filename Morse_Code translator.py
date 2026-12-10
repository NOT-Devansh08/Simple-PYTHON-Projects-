morse_dict = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..", "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...", "8": "---..",
    "9": "----.", " ": "/"
}

reverse_dict = {value: key for key, value in morse_dict.items()}


def text_to_morse(text: str) -> str:
    return " ".join(morse_dict.get(ch, "?") for ch in text.upper())


def morse_to_text(code: str) -> str:
    tokens = code.strip().split()
    return "".join(reverse_dict.get(token, "?") for token in tokens)


choice = input("Enter 1 for Text -> Morse, or 2 for Morse -> Text: ").strip()

if choice == "1":
    text = input("Enter text to encode: ")
    print("Morse Code:", text_to_morse(text))
elif choice == "2":
    code = input("Enter Morse code (space-separated letters, '/' for spaces): ")
    print("Decoded Text:", morse_to_text(code))
else:
    print("Invalid choice!")
