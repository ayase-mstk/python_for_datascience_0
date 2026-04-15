import sys
from ft_filter import ft_filter


def main(text: str, n: int):
    print(ft_filter(lambda x: len(x) >= n, text.split()))


if __name__ == "__main__":
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")

        # 第2引数を整数に変換
        try:
            int_arg = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")

        main(sys.argv[1], int_arg)
    except AssertionError as e:
        print(f"AssertionError: {e}")
        sys.exit(1)
