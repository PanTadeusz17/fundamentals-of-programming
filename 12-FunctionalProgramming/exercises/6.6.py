def main():
    employees = [
        ("Smith", "Lucy"), ("Jones", "Janet"), ("Lee", "Jerry"),
        ("Jackson", "Peter"), ("Johnson", "Rick"),
        ("Lewis", "Terry"), ("Clarke", "Robin")
    ]
    formatted = list(map(lambda e: f"{e[0].upper()}, {e[1]}", employees))

    for person in formatted:
        print(person)


if __name__ == "__main__":
    main()
