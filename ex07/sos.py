import sys

# モールス符号マッピング定数
NESTED_MORSE = {
    " ": "/",
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
}


def text_to_morse(text: str):
    # before refactor
    # for item in text:
    #    if item.upper() not in NESTED_MORSE:
    #
    # for item in text:
    #    print(NESTED_MORSE[item.upper()], end=" ")
    # print()

    # after refactor
    if not all(char.upper() in NESTED_MORSE for char in text):
        raise AssertionError("the arguments are bad")

    return " ".join(NESTED_MORSE[char.upper()] for char in text)


def main():
    if len(sys.argv) != 2:
        raise AssertionError("the arguments are bad")
    print(text_to_morse(sys.argv[1]))


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print(f"AssertionError: {e}")
        sys.exit(1)
