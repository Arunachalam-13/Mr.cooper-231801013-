import time
import uuid

#movie class
class Movie:
    def __init__(self, movie_id, title, language):
        self.movie_id = movie_id
        self.title = title
        self.language = language
        self.showtimes = []

    def add_showtime(self, showtime):
        self.showtimes.append(showtime)


#class for seat
class Seat:
    def __init__(self, seat_id, category, price):
        self.seat_id = seat_id
        self.category = category
        self.price = price
        self.status = "AVAILABLE"
        self.lock_time = None
    #locking the availabe seat
    def lock(self):
        if self.status == "AVAILABLE":
            self.status = "LOCKED"
            self.lock_time = time.time()
            return True
        return False
    #setting the timer
    def is_lock_expired(self):
        if self.lock_time and (time.time() - self.lock_time > 15):
            self.release()
    #locks the booked seats
    def book(self):
        if self.status == "LOCKED":
            self.status = "BOOKED"
            return True
        return False
    #realising setting the timer for the available seats
    def release(self):
        self.status = "AVAILABLE"
        self.lock_time = None


#class for screen
class Screen:
    def __init__(self, screen_id, rows=5, cols=6):
        self.screen_id = screen_id
        self.rows = rows
        self.cols = cols
        self.seats = []
        #creating the seating arrangement in the 2d matrix
        seat_id = 1
        for r in range(rows):
            row_letter = chr(65 + r)
            row_seats = []
            for c in range(1, cols + 1):
                seat = Seat(seat_id, "Gold", 300)
                seat.label = f"{row_letter}{c}"
                row_seats.append(seat)
                seat_id += 1

            self.seats.append(row_seats)
    #diplaying the seat status
    def show_seats(self):
        print("\n Seat Layout\n")
        for row in self.seats:
            for seat in row:
                print(f"{seat.label}:{seat.status[0]}", end="  ")
            print()



# class for show times
class Showtime:
    def __init__(self, show_id, movie, screen, time_slot):
        self.show_id = show_id
        self.movie = movie
        self.screen = screen
        self.time_slot = time_slot

#class for the payment
class Payment:
    def process(self, amount):
        print(f"\n Processing payment of ₹{amount}...")
        time.sleep(1)
        return True


#class for booking status
class Booking:
    def __init__(self, showtime, seats):
        self.booking_id = str(uuid.uuid4())
        self.showtime = showtime
        self.seats = seats
        self.amount = sum(seat.price for seat in seats)
        self.status = "PENDING"
     #confirms the seat booking status
    def confirm(self):
        payment = Payment()

        if not payment.process(self.amount):
            print(" Payment Failed")
            return False

        for seat in self.seats:
            if not seat.book():
                print(" Booking Failed")
                return False

        self.status = "CONFIRMED"
        self.generate_ticket()
        return True
    #cancel function for the ticket booking
    def cancel(self):
        if hasattr(self, "status") and self.status == "CANCELLED":
            print(" Already cancelled")
            return

         # refund ploicy 75% refund if seat is premium , 50% refund if it is goald and no refund for the silver 
        refund = 0
        for seat in self.seats:
            if seat.category == "Premium":
                refund += seat.price * 0.75 #75% refund
            elif seat.category == "Gold":
                refund += seat.price * 0.5 #50% refund
            else:
                refund += 0  # No refund for Silver

            seat.release()

        self.status = "CANCELLED"
        print(f"\n Booking Cancelled")
        print(f" Refund Amount: ₹{refund}")
    #generating the ticket after the booking status completed
    def generate_ticket(self):
        print("\n E-Ticket Generated")
        print(f"Booking ID: {self.booking_id}")
        print(f"Movie: {self.showtime.movie.title}")
        print(f"Time: {self.showtime.time_slot}")
        print("Seats:", [s.seat_id for s in self.seats])
        print(f"Total Paid: ₹{self.amount}")

    




#showa how many screen?
screen = Screen(1)

# what are the movie playing
movie1 = Movie(1, "Leo", "Tamil")
movie2 = Movie(2, "Jawan", "Hindi")

# show timings for the movie

show1 = Showtime(101, movie1, screen, "10:00 AM")
show2 = Showtime(102, movie1, screen, "1:00 PM")
show3 = Showtime(103, movie1, screen, "4:00 PM")
show4 = Showtime(104, movie1, screen, "7:00 PM")
show5 = Showtime(105, movie1, screen, "10:00 PM")
show6 = Showtime(201, movie2, screen, "11:00 AM")
show7 = Showtime(202, movie2, screen, "2:00 PM")
show8 = Showtime(203, movie2, screen, "6:00 PM")

#allocaing the show timing for the movies
movie1.showtimes.extend([show1, show2, show3, show4, show5])
movie2.showtimes.extend([show6, show7, show8])


#movie library
movies = [movie1, movie2]



#available movies
print("\n Available Movies:")
for m in movies:
    print(f"{m.movie_id}. {m.title} ({m.language})")

#checks the valid input or not
while True:
    try:
        movie_choice = int(input("\nSelect movie (enter ID): "))

        selected_movie = next(
            (m for m in movies if m.movie_id == movie_choice),
            None
        )

        if selected_movie is None:
            print(" Invalid movie ID. Try again.")
            continue

        break

    except ValueError:
        print(" Please enter a valid number (e.g., 1)")

#selecting the show times

print(f"\n Showtimes for {selected_movie.title}:")
for s in selected_movie.showtimes:
    print(f"{s.show_id}. {s.time_slot}")


#checking for the valid input

while True:
    try:
        show_choice = int(input("\nSelect showtime (enter ID): "))

        selected_show = next(
            (s for s in selected_movie.showtimes if s.show_id == show_choice),
            None
        )

        if selected_show is None:
            print(" Invalid showtime ID. Try again.")
            continue

        break

    except ValueError:
        print(" Please enter a valid number (e.g., 101)")

#stores the selected seats in it 
selected_seats = []
#selection  of the seats and locking the selecing seats 
while True:
    selected_show.screen.show_seats()

    user_input = input("\nEnter seats (e.g., A1,B2): ").upper().split(",")
    

    selected_seats = []
    valid = True

    for label in user_input:
        found = False

        for row in selected_show.screen.seats:
            for seat in row:
                if seat.label == label:
                    found = True

                    if not seat.lock():
                        print(f" {label} not available")
                        valid = False
                    else:
                        selected_seats.append(seat)

        if not found:
            print(f" Invalid seat {label}")
            valid = False

    if valid and selected_seats:
        break


# gives the booking completion staatus 




booking = Booking(selected_show, selected_seats)
booking.confirm()
choice = input("\nDo you want to cancel booking? (yes/no): ")

if choice.lower() == "yes":
    booking.cancel()
#display's the process 
selected_show.screen.show_seats()