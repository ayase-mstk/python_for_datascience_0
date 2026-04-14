import sys


def main(text: str):
    punctuation: str = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    print(f"The text containes {sum(1 for c in text)} characters:")
    print(f"{sum(1 for c in text if c.isupper())} upper letters")
    print(f"{sum(1 for c in text if c.islower())} lower letters")
    print(f"{sum(1 for c in text if c in punctuation)} punctuation marks")
    print(f"{sum(1 for c in text if c.isspace())} spaces")
    print(f"{sum(1 for c in text if c.isdigit())} digits")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        text: str = str(sys.argv[1])
    else:
        # print("What is the text to count?")
        # text: str = sys.stdin.read()
        text: str = input("What is the text to count?\n") + "\n"
    main(text)
