def main():
    employees = [
        "SMITH Lucy", "JONES Janet", "LEE Jerry",
        "JACKSON Peter", "JOHNSON Rick",
        "LEWIS Terry", "CLARKE Robin"
    ]
    emp_j = list(filter(lambda e: e[0] == "J", employees))

    for emp in emp_j:
        print(emp)


if __name__ == "__main__":
    main()
