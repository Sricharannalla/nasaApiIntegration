# 🚀 NASA APOD Flask Demo

This is a simple **Flask + SQLite3** demo project that integrates with the **NASA Astronomy Picture of the Day (APOD) API**.  
It allows users to enter a date, fetch the NASA APOD image/video, save it to the database, and view their history.

---

## 📌 Features
- Search NASA APOD by date (YYYY-MM-DD)
- Display the image or video with explanation
- Save results in **SQLite3 database**
- View previously fetched results in a **history page**
- Responsive UI with modern styling

---

## ⚙️ Tech Stack
- **Backend:** Flask (Python)
- **Database:** SQLite3
- **Frontend:** HTML, Jinja2, CSS
- **API:** NASA APOD API (https://api.nasa.gov/)

---

## 📂 Project Structure
nasa-api-integration/
│── app.py # Flask backend
│── templates/
│ ├── index.html # Main search page
│ ├── history.html # History page
│── static/
│ └── style.css # Styling
│── nasa.db # SQLite database (auto-created)
│── README.md # Project documentation


---

📊 Data Flow (Input → Process → Output)

Input → User enters a date (YYYY-MM-DD) in the form.

Process → Flask calls the NASA APOD API with the selected date.

Database → Response (title, URL, explanation) is stored in SQLite3.

Output → The result is shown on the page, and user can check their history anytime.
