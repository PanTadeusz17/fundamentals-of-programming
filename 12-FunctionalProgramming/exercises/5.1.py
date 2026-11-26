from functools import reduce


def main():
    numbers = [1, 2, 3, 4, 5]
    result = reduce(lambda x, y: x + y, numbers)
    print(result)


if __name__ == "__main__":
    main()
