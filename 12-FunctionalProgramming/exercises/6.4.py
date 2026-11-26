def main():
    numbers = list(range(1, 21))
    cubes = list(map(lambda x: x ** 3, numbers))
    print(cubes)


if __name__ == "__main__":
    main()
