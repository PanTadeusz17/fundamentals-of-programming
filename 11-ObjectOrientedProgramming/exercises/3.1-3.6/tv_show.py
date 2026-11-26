from tv import TV


def main():
    tv = TV()
    tv.show_status()
    tv.turn_on()
    tv.show_status()

    tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "HBO"])
    tv.show_channels()

    tv.set_channel(4)
    tv.increase_volume()
    tv.increase_volume()
    tv.show_status()

    tv.set_channel(10)
    tv.decrease_volume()
    tv.show_status()

    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
