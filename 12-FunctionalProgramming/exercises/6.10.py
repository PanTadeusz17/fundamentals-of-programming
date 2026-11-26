import matplotlib.pyplot as plt


def main():
    temps = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}
    cities = list(map(lambda item: item[0], temps.items()))
    values = list(map(lambda item: item[1], temps.items()))

    plt.bar(cities, values)
    plt.title("Temperatures in Polish Cities")
    plt.xlabel("City")
    plt.ylabel("Temperature (°C)")
    plt.show()


if __name__ == "__main__":
    main()
