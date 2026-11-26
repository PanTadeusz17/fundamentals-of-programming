def ms_to_kmh(ms):
    return int(ms * 3.6)


def main():
    print(f"10 m/s = {ms_to_kmh(10)} km/h")
    print(f"35 m/s = {ms_to_kmh(35)} km/h")


if __name__ == "__main__":
    main()
