# 🌍 TripNest – Travel Booking System

TripNest is a web-based travel booking application developed using Python Flask and MySQL. It allows users to explore travel destinations, browse travel packages, book trips, manage bookings, and view their travel details through a simple web interface.

## ✨ Features

- **User Registration:** Create a new user account.
- **User Login and Logout:** Access the application using registered credentials.
- **Travel Packages:** Browse available travel packages and destination details.
- **Destination Search:** Search for travel packages by location.
- **Package Details:** View information about individual travel packages.
- **Trip Booking:** Select a travel package, enter traveler details, and choose a travel date.
- **Payment Record:** Record payment method and booking payment details within the application.
- **Booking Confirmation:** View booking confirmation details.
- **My Bookings:** View upcoming, completed, and cancelled bookings.
- **Cancel Booking:** Cancel an existing booking.
- **User Dashboard:** View booking statistics and travel information.
- **Travel Reports:** View booking-related reports.

## 🛠️ Technologies Used

- **Backend:** Python, Flask
- **Database:** MySQL
- **Frontend:** HTML5, CSS3, JavaScript
- **Templating Engine:** Jinja2
- **Database Connector:** MySQL Connector/Python

## 📁 Project Structure

```text
travel_booking_project/
├── app.py
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── packages.html
│   ├── package_details.html
│   ├── booking.html
│   ├── payment.html
│   ├── confirmation.html
│   ├── dashboard.html
│   ├── my_bookings.html
│   └── reports.html
└── static/
    ├── style.css
    ├── script.js
    └── images/
```

*The structure above is illustrative; adjust it to match the files in your project.*

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.x
- MySQL Server
- pip (Python package manager)

### 1. Clone the repository

Replace `YOUR_GITHUB_REPOSITORY_URL` with your repository URL.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd travel_booking_project
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install Flask mysql-connector-python
```

If your project has a `requirements.txt`, use:

```bash
pip install -r requirements.txt
```

### 4. Configure the MySQL database

Create a MySQL database named `travel_booking`, then configure the database connection using your own credentials.

Ensure the tables and sample travel-package records required by the application are created before starting it. The project ZIP does not include a database schema, so add your schema or setup instructions if needed.

### 5. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

The address and port may differ depending on your Flask configuration.

## 🔐 Security Notes

- Store database credentials and Flask secret keys in environment variables.
- Never commit passwords, API keys, or other secrets to a public repository.
- If any credentials have already been exposed, rotate them.
- Use secure password hashing and production-safe settings before deploying.

## 🚀 Future Improvements

- Integrate a secure online payment gateway.
- Add email notifications for booking confirmations.
- Improve account security and password recovery.
- Deploy the application to a cloud hosting platform.
- Add advanced destination filters and booking analytics.

## 📌 Project Information

- **Project Name:** TripNest – Travel Booking System
- **Project Type:** Web Application
- **Purpose:** To simplify travel package discovery, trip booking, and booking management through a web-based platform.

---

*Built with Python, Flask, MySQL, HTML, CSS, and JavaScript.*
