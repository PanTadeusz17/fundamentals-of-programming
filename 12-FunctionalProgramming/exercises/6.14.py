def is_incorrect(capacity, tolerance_pct):
    margin = capacity * (tolerance_pct / 100)
    min_val = capacity - margin
    max_val = capacity + margin
    return lambda volume: volume < min_val or volume > max_val


def main():
    capacity = 500
    tolerance = 2
    bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

    incorrect = list(filter(is_incorrect(capacity, tolerance), bottles))
    incorrect_pct = (len(incorrect) / len(bottles)) * 100

    print(f"Bottle capacity:    {capacity}ml")
    print(f"Filling tolerance:  {tolerance}%")
    print(f"Filled bottles:     {','.join(str(b) for b in bottles)}")
    print(f"Incorrectly filled: {incorrect_pct:.0f}%")


if __name__ == "__main__":
    main()
