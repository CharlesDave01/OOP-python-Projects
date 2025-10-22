class Room:
    def __init__(self, room_number, price):
        self.room_number = room_number
        self.price = price
        self.is_booked = False  # room is available by default

    def book(self):
        self.is_booked = True

    def unbook(self):
        self.is_booked = False


class Hotel:
    def __init__(self):
        self.rooms = [
            Room(1, 1500),
            Room(2, 1500),
            Room(3, 2000),
            Room(4, 2000)
        ]
        self.booked_rooms = []
        self.rooms[1].is_booked = True

    def show_menu(self):
        print("\n---- Welcome to HOTELEL ----")
        for room in self.rooms:
            status = "Booked" if room.is_booked else "Available"
            print(f"Room {room.room_number} - {room.price} PHP - {status}")

    def book_room(self, room_number):
        for room in self.rooms:
            if room.room_number == room_number:
                if not room.is_booked:
                    room.book()
                    self.booked_rooms.append(room)
                    print(f" You booked Room {room.room_number} for {room.price} PHP!")
                    return
                else:
                    print(" Sorry, that room is already booked.")
                    return
        print("❌ Room not found.")

    def show_booked_rooms(self):
        if not self.booked_rooms:
            print("You have no booked rooms yet.")
        else:
            print("\n Your Booked Rooms:")
            for room in self.booked_rooms:
                print(f"- Room {room.room_number} ({room.price} PHP)")


def main():
    hotel = Hotel()

    while True:
        print("\n=== Welcome to Tagaytay Hotel ===")
        print("1. Show Available Rooms")
        print("2. Book a Room")
        print("3. Show My Bookings")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            hotel.show_menu() 
        elif choice == "2":
            try:
                room_number = int(input("Enter room number to book: "))
                hotel.book_room(room_number)
            except ValueError:
                print(" Invalid input. Please enter a room number.")
        elif choice == "3":
            hotel.show_booked_rooms()
        elif choice == "4":
            print(" Thank you for visiting Tagaytay Hotel!")
            break
        else:
            print(" Invalid choice. Try again.")


if __name__ == "__main__":
    main()
