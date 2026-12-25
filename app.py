from flask import Flask, render_template, request, redirect, session , flash
import mysql.connector
from datetime import date
import re

app = Flask(__name__)

app.secret_key = "tripnest_secret_key"


# DATABASE CONNECTION
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin123",
    database="travel_booking"
)


# HOME PAGE
# @app.route('/')
# def home():
#     return render_template("index.html")
@app.route('/')
def home():

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM packages LIMIT 6")

    packages = cursor.fetchall()

    return render_template("index.html", packages=packages)


# LOGIN PAGE
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == "POST":

        email = request.form['email']
        if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
            return "Invalid email format"
        password = request.form['password']

        # cursor = db.cursor()
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )

        user = cursor.fetchone()

        if user:
            session.clear() 
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_email'] = user['email']
            flash("Login successful!", "success")

            return redirect('/')

        else:
            flash("Wrong email or password", "error")

    return render_template("login.html")
# @app.route('/login', methods=['GET', 'POST'])
# def login():

#     if request.method == "POST":

#         email = request.form['email']
#         password = request.form['password']

#         cursor = db.cursor()

#         cursor.execute(
#             "SELECT * FROM users WHERE email=%s AND password=%s",
#             (email, password)
#         )

#         user = cursor.fetchone()

#         if user:
#             session['user_id'] = user[0]
#             session['user_name'] = user[1]

#             return redirect('/')

#         else:
#             return "Invalid email or password"

#     return render_template("login.html")

# @app.route('/packages')
# def packages():


#     cursor = db.cursor(dictionary=True)

#     cursor.execute("SELECT * FROM packages")

#     packages = cursor.fetchall()

#     return render_template("packages.html", packages=packages)
@app.route('/packages')
def packages():

    location = request.args.get('location')

    cursor = db.cursor(dictionary=True)

    if location:
        cursor.execute(
            "SELECT * FROM packages WHERE location LIKE %s",
            ('%' + location + '%',)
        )
    else:
        cursor.execute("SELECT * FROM packages")

    packages = cursor.fetchall()

    return render_template("packages.html", packages=packages)

# @app.route('/package/<int:id>')
# def package_details(id):

#     cursor = db.cursor(dictionary=True)

#     cursor.execute("SELECT * FROM packages WHERE id=%s", (id,))

#     package = cursor.fetchone()

#     return render_template("package_details.html", package=package)
@app.route('/package/<int:id>')
def package_details(id):

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM packages WHERE id=%s", (id,))
    package = cursor.fetchone()

    from_booking = request.args.get('from_booking')

    return render_template(
        "package_details.html",
        package=package,
        from_booking=from_booking
    )

@app.route('/book/<int:package_id>', methods=['GET','POST'])
def book(package_id):

    if 'user_id' not in session:
        return redirect('/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM packages WHERE id=%s",(package_id,))
    package = cursor.fetchone()

    if request.method == "POST":

        name = request.form['name']
        email = request.form['email']
        if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
            return "Invalid email format"
        travelers = request.form['travelers']
        travel_date = request.form['travel_date']

        # cursor.execute(
        # "INSERT INTO bookings (user_id,package_id,travel_date,people_count) VALUES (%s,%s,%s,%s)",
        # (session['user_id'],package_id,travel_date,travelers)
        # )
        cursor.execute("""
          INSERT INTO bookings 
          (user_id, package_id, travel_date, people_count, booking_date, status)
          VALUES (%s,%s,%s,%s,%s,'BOOKED')
          """, (
              session['user_id'],
              package_id,
              travel_date,
              travelers,
              date.today()
          ))

        db.commit()
        booking_id = cursor.lastrowid
        return redirect(f'/payment/{booking_id}')
        # return redirect('/dashboard')
    # return render_template("booking.html", package=package)
    return render_template(
        "booking.html",
        package=package,
        name=session.get('user_name'),
        email=session.get('user_email')
    )

# LOGOUT
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


@app.route('/register', methods=['GET','POST'])
def register():

    if request.method == "POST":

        name = request.form['name']
        email = request.form['email']
        if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
            return "Invalid email format"
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            flash("Passwords do not match", "error")
            return redirect('/register')

        cursor = db.cursor()

        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        existing = cursor.fetchone()

        if existing:
            flash("Email already registered", "error")
            return redirect('/register')

        cursor.execute(
            "INSERT INTO users (name,email,password) VALUES (%s,%s,%s)",
            (name,email,password)
        )

        db.commit()

        flash("Registration successful! Please login.", "success")

        return redirect('/login')

    return render_template("register.html")
# @app.route('/register', methods=['GET','POST'])
# def register():

#     if request.method == "POST":

#         name = request.form['name']
#         email = request.form['email']
#         password = request.form['password']
#         confirm_password = request.form['confirm_password']

#         if password != confirm_password:
#             return "Passwords do not match"

#         cursor = db.cursor()

#         cursor.execute(
#         "INSERT INTO users (name,email,password) VALUES (%s,%s,%s)",
#         (name,email,password)
#         )

#         db.commit()

#         return redirect('/login')

#     return render_template("register.html")

# @app.route('/dashboard')
# def dashboard():

#     if 'user_id' not in session:
#         return redirect('/login')

#     return render_template("dashboard.html")
# @app.route('/dashboard')
# def dashboard():

#     if 'user_id' not in session:
#         return redirect('/login')

#     cursor = db.cursor(dictionary=True)

#     # TOTAL BOOKINGS
#     # cursor.execute("""
#     #     SELECT COUNT(*) AS total_bookings
#     #     FROM bookings
#     #     WHERE user_id=%s
#     # """, (session['user_id'],))
#     cursor.execute("""
#     SELECT COUNT(*) AS total_bookings
#     FROM bookings
#     WHERE user_id=%s 
#     AND status = 'BOOKED'
#     """, (session['user_id'],))

#     total_bookings = cursor.fetchone()['total_bookings']


#     # UPCOMING TRIPS
#     cursor.execute("""
#         SELECT COUNT(*) AS upcoming_trips
#         FROM bookings
#         WHERE user_id=%s AND travel_date >= CURDATE()
#     """, (session['user_id'],))

#     upcoming_trips = cursor.fetchone()['upcoming_trips']


#     # DESTINATIONS VISITED
#     cursor.execute("""
#         SELECT COUNT(DISTINCT package_id) AS destinations
#         FROM bookings
#         WHERE user_id=%s AND travel_date < CURDATE()
#     """, (session['user_id'],))

#     destinations = cursor.fetchone()['destinations']


#     return render_template(
#         "dashboard.html",
#         total_bookings=total_bookings,
#         upcoming_trips=upcoming_trips,
#         destinations=destinations
#     )
@app.route('/dashboard')
def dashboard():

    if 'user_id' not in session:
        return redirect('/login')

    cursor = db.cursor(dictionary=True)

    # ✅ TOTAL BOOKINGS (only active ones)
    # cursor.execute("""
    #     SELECT COUNT(*) AS total_bookings
    #     FROM bookings
    #     WHERE user_id=%s AND status='BOOKED'
    # """, (session['user_id'],))
    # total_bookings = cursor.fetchone()['total_bookings']
    
        # cursor.execute("""
    #     SELECT COUNT(*) AS total_bookings
    #     FROM bookings
    #     WHERE user_id=%s
    # """, (session['user_id'],))
    cursor.execute("""
    SELECT COUNT(*) AS total_bookings
    FROM bookings
    WHERE user_id=%s 
    AND status = 'BOOKED'
    """, (session['user_id'],))

    total_bookings = cursor.fetchone()['total_bookings']


    # ✅ UPCOMING TRIPS (future + not cancelled)
    cursor.execute("""
        SELECT COUNT(*) AS upcoming_trips
        FROM bookings
        WHERE user_id=%s 
        AND travel_date >= CURDATE()
        AND status='BOOKED'
    """, (session['user_id'],))
    upcoming_trips = cursor.fetchone()['upcoming_trips']


    # ✅ COMPLETED TRIPS (past + not cancelled)
    # cursor.execute("""
    #     SELECT COUNT(*) AS completed_trips
    #     FROM bookings
    #     WHERE user_id=%s 
    #     AND travel_date < CURDATE()
    #     AND status='BOOKED'
    # """, (session['user_id'],))
    # completed_trips = cursor.fetchone()['completed_trips']
    cursor.execute("""
        SELECT COUNT(DISTINCT package_id) AS destinations
        FROM bookings
        WHERE user_id=%s AND travel_date < CURDATE()
    """, (session['user_id'],))

    destinations = cursor.fetchone()['destinations']


    return render_template(
        "dashboard.html",
        total_bookings=total_bookings,
        upcoming_trips=upcoming_trips,
        destinations=destinations
    )
# @app.route('/my_bookings')
# def my_bookings():

#     if 'user_id' not in session:
#         return redirect('/login')

#     cursor = db.cursor(dictionary=True)

#     cursor.execute("""
#     SELECT bookings.id AS booking_id,
#            bookings.package_id,
#            bookings.travel_date,
#            bookings.people_count,
#            packages.title,
#            packages.image,
#            packages.location
#     FROM bookings
#     JOIN packages ON bookings.package_id = packages.id
#     WHERE bookings.user_id = %s
#     ORDER BY bookings.travel_date DESC
#     """, (session['user_id'],))

#     bookings = cursor.fetchall()

#     today = date.today()

#     for booking in bookings:

#         travel_date = booking['travel_date']

#         # convert string to date if needed
#         if isinstance(travel_date, str):
#             travel_date = date.fromisoformat(travel_date)

#         days_left = (travel_date - today).days

#         if days_left < 0:
#             booking['status'] = "Completed"

#         elif days_left <= 7:
#             booking['status'] = "Upcoming"

#         else:
#             booking['status'] = "Confirmed"

#     return render_template(
#         "my_bookings.html",
#         bookings=bookings
#     )
@app.route('/my_bookings')
def my_bookings():

    if 'user_id' not in session:
        return redirect('/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
    SELECT bookings.*, packages.title, packages.image, packages.location
    FROM bookings
    JOIN packages ON bookings.package_id = packages.id
    WHERE bookings.user_id = %s
    ORDER BY bookings.travel_date DESC
    """, (session['user_id'],))

    bookings = cursor.fetchall()

    upcoming = []
    completed = []
    cancelled = []

    today = date.today()

    for b in bookings:

        # if you already have status column
        if b.get('status') == 'CANCELLED':
            cancelled.append(b)

        else:
            if b['travel_date'] >= today:
                upcoming.append(b)
            else:
                completed.append(b)

    return render_template(
        "my_bookings.html",
        upcoming=upcoming,
        completed=completed,
        cancelled=cancelled
    )


@app.route('/payment/<int:booking_id>', methods=['GET','POST'])
def payment(booking_id):

    if 'user_id' not in session:
        return redirect('/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
    SELECT bookings.*, packages.price, packages.title
    FROM bookings
    JOIN packages ON bookings.package_id = packages.id
    WHERE bookings.id=%s
    """,(booking_id,))

    booking = cursor.fetchone()

    total_amount = booking['price'] * booking['people_count']

    if request.method == "POST":

        method = request.form['payment_method']

        cursor.execute("""
        INSERT INTO payments (booking_id,user_id,amount,payment_method,payment_status)
        VALUES (%s,%s,%s,%s,%s)
        """,
        (booking_id,session['user_id'],total_amount,method,"Paid"))

        db.commit()
        return redirect(f'/confirmation/{booking_id}')
        # return redirect('/dashboard')

    return render_template(
        "payment.html",
        booking=booking,
        total=total_amount
    )
@app.route('/confirmation/<int:booking_id>')
def confirmation(booking_id):

    if 'user_id' not in session:
        return redirect('/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
    SELECT bookings.*, packages.title, packages.price,
           users.name, payments.payment_method
    FROM bookings
    JOIN packages ON bookings.package_id = packages.id
    JOIN users ON bookings.user_id = users.id
    JOIN payments ON payments.booking_id = bookings.id
    WHERE bookings.id=%s
    """, (booking_id,))

    booking = cursor.fetchone()

    total = booking['price'] * booking['people_count']

    return render_template(
        "confirmation.html",
        booking=booking,
        total=total
    )

@app.route('/cancel_booking/<int:booking_id>')
def cancel_booking(booking_id):

    if 'user_id' not in session:
        return redirect('/login')

    cursor = db.cursor()

    cursor.execute("""
    UPDATE bookings 
    SET status='CANCELLED', cancelled_date=CURDATE()
    WHERE id=%s AND user_id=%s
    """, (booking_id, session['user_id']))

    db.commit()

    return redirect('/my_bookings')
# @app.route('/cancel_booking/<int:booking_id>')
# def cancel_booking(booking_id):

#     if 'user_id' not in session:
#         return redirect('/login')

#     cursor = db.cursor()

#     cursor.execute(
#         "DELETE FROM bookings WHERE id=%s AND user_id=%s",
#         (booking_id, session['user_id'])
#     )

#     db.commit()

#     flash("Booking cancelled successfully!", "success")

#     return redirect('/my_bookings')
@app.route('/reports')
def reports():

    if 'user_id' not in session:
        return redirect('/login')

    cursor = db.cursor(dictionary=True)

    cursor.execute("""
    SELECT users.name AS username,
           packages.location AS country,
           bookings.booking_date,
           bookings.travel_date,
           bookings.status
    FROM bookings
    JOIN users ON bookings.user_id = users.id
    JOIN packages ON bookings.package_id = packages.id
    WHERE bookings.user_id = %s
    ORDER BY bookings.booking_date DESC
    """, (session['user_id'],))

    reports = cursor.fetchall()

    return render_template("reports.html", reports=reports)

if __name__ == "__main__":
    app.run(debug=True)

