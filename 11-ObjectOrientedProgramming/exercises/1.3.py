class TaxiRide:
    def __init__(self, rate_per_km):
        self.rate_per_km = rate_per_km
        self.distance = 0
        self.fare = 0

    def calculate_fare(self, distance):
        self.distance = distance
        self.fare = self.distance * self.rate_per_km

    def print_receipt(self):
        print(f"Distance: {self.distance} km, Rate: {self.rate_per_km} PLN/km, Fare: {self.fare:.2f} PLN")


def main():
    ride1 = TaxiRide(3.50)
    ride1.calculate_fare(12)
    ride1.print_receipt()

    ride2 = TaxiRide(4.00)
    ride2.calculate_fare(8.5)
    ride2.print_receipt()


if __name__ == "__main__":
    main()
