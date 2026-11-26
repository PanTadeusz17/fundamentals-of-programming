def main():
    distance = float(input("Enter distance in km: "))
    hours = int(input("Enter number of travel hours: "))
    minutes = int(input("Enter number of travel minutes: "))

    avg_speed = lambda d, h, m: d / (h + m / 60)
    print(f"Average speed: {avg_speed(distance, hours, minutes):.1f} km/h")


if __name__ == "__main__":
    main()
