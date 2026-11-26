def main():
    test_results = [
        {"name": "Peter", "result": 27},
        {"name": "Anna", "result": 63},
        {"name": "Robert", "result": 92},
        {"name": "Paul", "result": 46},
        {"name": "Barbara", "result": 52}
    ]
    mid_students = list(filter(lambda s: 50 <= s["result"] <= 70, test_results))

    for student in mid_students:
        print(f"{student['name']}: {student['result']}")


if __name__ == "__main__":
    main()
