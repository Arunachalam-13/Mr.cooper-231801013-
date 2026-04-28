# Movie Ticket Booking System

##  Problem Statement

Design and implement a Movie Ticket Booking System for a multiplex.
The system should allow users to:

* Browse movies
* View available showtimes
* Select seats using a row-column layout
* Make payments
* Receive booking confirmation and ticket details
* Cancel bookings with applicable refunds

---

## Approach / Logic Used

The system is implemented using **Object-Oriented Programming (OOP)** principles.

###  Core Classes

* **Movie** → Stores movie details and associated showtimes
* **Showtime** → Represents a movie screening at a specific time
* **Screen** → Manages seat layout (row × column format like A1, B2)
* **Seat** → Handles seat state (AVAILABLE, LOCKED, BOOKED)
* **Booking** → Manages booking, confirmation, and cancellation
* **Payment** → Simulates payment processing

---

###  Key Features

*  Row-column seat representation (A1, B2, etc.)
*  Seat locking mechanism to prevent double booking
*  Payment simulation before confirmation
*  Automatic ticket generation with booking details
*  Booking cancellation with refund logic
*  Input validation and error handling

---

##  System Workflow

```text
User → Select Movie → Select Showtime → View Seats
     → Select Seats → Seat Lock → Payment
     → Booking Confirmed → Ticket Generated
     → (Optional) Cancel Booking → Refund
```

---

##  Business Rules Implemented

* Seats must be **locked before booking**
* Only **locked seats can be booked**
* Seats become **AVAILABLE again after cancellation**
* Refund policy based on seat category:

  * Premium → 75%
  * Gold → 50%
  * Silver → No refund

---

##  Steps to Run the Code

1. Install Python (version 3.x)
2. Clone the repository:

   ```
   git clone https://github.com/Arunachalam-13/Mr.cooper-231801013-.git
   ```
3. Navigate to project folder:

   ```
   cd Movie-Ticket-Booking-System
   ```
4. Run the program:

   ```
   python movie_booking.py
   ```

---

##  Sample Output

```
Available Movies:
1. Leo (Tamil)
2. Jawan (Hindi)

Select movie: 2

Showtimes:
201 → 11:00 AM
202 → 2:00 PM

Seat Layout:
A1:A A2:A A3:A ...

Enter seats: A1,A2

Processing payment...

E-Ticket Generated
Movie: Jawan
Time: 2:00 PM
Seats: ['A1', 'A2']
Total Paid: ₹600
```

---

##  OOP Concepts Used

* Classes & Objects
* Encapsulation
* Separation of concerns
* Modular design

---

##  Project Structure

```
Movie-Ticket-Booking-System/
│
├── movie_booking.py
└── README.md
```

---

##  Future Enhancements

* Database integration (MySQL / SQLite)
* GUI (Tkinter / Web-based UI)
* Multiple users & concurrency handling
* Real payment gateway integration
* Admin panel for managing movies and shows

---


