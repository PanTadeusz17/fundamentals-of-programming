class Phone:
    def __init__(self, brand, battery_level):
        self.brand = brand
        self.battery_level = battery_level
        self.is_locked = True

    def unlock(self):
        self.is_locked = False
        print(f"{self.brand} unlocked.")

    def charge(self, percent):
        self.battery_level = min(100, self.battery_level + percent)
        print(f"Battery charged to {self.battery_level}%.")

    def display_status(self):
        state = "Locked" if self.is_locked else "Unlocked"
        print(f"Phone: {self.brand}, Battery: {self.battery_level}%, Status: {state}")


def main():
    my_phone = Phone("Samsung", 45)
    my_phone.display_status()
    my_phone.unlock()
    my_phone.charge(30)
    my_phone.display_status()


if __name__ == "__main__":
    main()
