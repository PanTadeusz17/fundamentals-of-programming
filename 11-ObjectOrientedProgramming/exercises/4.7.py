class Statistics:
    def __init__(self):
        self.numbers = []

    def add_number(self):
        num = float(input("Enter a number: "))
        self.numbers.append(num)

    def display_numbers(self):
        print("Numbers:", " ".join(str(n) for n in self.numbers))

    def greatest(self):
        return max(self.numbers)

    def smallest(self):
        return min(self.numbers)

    def mean(self):
        return sum(self.numbers) / len(self.numbers)

    def median(self):
        sorted_nums = sorted(self.numbers)
        n = len(sorted_nums)
        mid = n // 2
        if n % 2 == 1:
            return sorted_nums[mid]
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2

    def print_stats(self):
        print(f"Minimum: {self.smallest()}")
        print(f"Maximum: {self.greatest()}")
        print(f"Arithmetic mean: {self.mean():.2f}")
        print(f"Median: {self.median()}")


def main():
    stats = Statistics()
    # Wpisz kolejno z klawiatury: 12, 37, 6, 9, 17
    for _ in range(5):
        stats.add_number()

    stats.display_numbers()
    stats.print_stats()


if __name__ == "__main__":
    main()
