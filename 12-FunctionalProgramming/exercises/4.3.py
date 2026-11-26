def main():
    grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]
    positive_grades = list(filter(lambda g: g != 2.0, grades))
    mean = sum(positive_grades) / len(positive_grades)

    print(f"Arithmetic mean for grades <> 2.0 is {mean:.2f}")


if __name__ == "__main__":
    main()
