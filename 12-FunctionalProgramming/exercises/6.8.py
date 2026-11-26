def min_pts(limit):
    return lambda pts: pts >= limit


def main():
    results = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]
    for threshold in [70, 40, 30]:
        passed = list(filter(min_pts(threshold), results))
        print(f"Min {threshold} pts: {passed}")


if __name__ == "__main__":
    main()
