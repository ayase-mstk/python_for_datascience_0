import sys

# モールス符号マッピング定数
NESTED_MORSE = {
    ' ': '/',
    'A': '.-',
    'B': '-...',
    'C': '-.-.',
    'D': '-..',
    'E': '.',
    'F': '..-.',
    'G': '--.',
    'H': '....',
    'I': '..',
    'J': '.---',
    'K': '-.-',
    'L': '.-..',
    'M': '--',
    'N': '-.',
    'O': '---',
    'P': '.--.',
    'Q': '--.-',
    'R': '.-.',
    'S': '...',
    'T': '-',
    'U': '..-',
    'V': '...-',
    'W': '.--',
    'X': '-..-',
    'Y': '-.--',
    'Z': '--..',
    '0': '-----',
    '1': '.----',
    '2': '..---',
    '3': '...--',
    '4': '....-',
    '5': '.....',
    '6': '-....',
    '7': '--...',
    '8': '---..',
    '9': '----.',
}

def main(text: str):
    for item in text:
        if item.upper() not in NESTED_MORSE:
            raise AssertionError("the arguments are bad")

    for item in text:
        print(NESTED_MORSE[item.upper()], end=" ")
    print()

if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise AssertionError("the arguments are bad")
        main(sys.argv[1])
    except AssertionError as e:
        print(f"AssertionError: {e}")
        sys.exit(1)
