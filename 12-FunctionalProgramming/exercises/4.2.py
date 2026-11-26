def main():
    speeds = [48, 47, 54, 50, 42, 68, 39, 46]
    too_high = list(filter(lambda s: s > 50, speeds))

    print("Recorded values:", ",".join(str(s) for s in speeds))
    print("Speed too high:", ",".join(str(s) for s in too_high))


if __name__ == "__main__":
    main()
