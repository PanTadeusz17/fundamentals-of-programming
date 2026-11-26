from functools import reduce


def main():
    numbers = [2, 4, 6, 3, 7, 5]
    even_numbers = filter(lambda x: x % 2 == 0, numbers)
    result = reduce(lambda x, y: x + y, even_numbers)
    print(result)


if __name__ == "__main__":
    main()
