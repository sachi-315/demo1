import streamlit as st
st.title("FITTRACK")
st.write("welcome to FITTRACK, your personal fitness tracking application!")
import streamlit as st
import sqlite3
import datetime

# ---------- Database Connection ----------
def con():
    c = sqlite3.connect("fittrack.db", check_same_thread=False)
    cr = c.cursor()

    cr.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        gender TEXT
    )
    ''')

    cr.execute('''
    CREATE TABLE IF NOT EXISTS workouts (
        wid INTEGER PRIMARY KEY AUTOINCREMENT,
        userid INTEGER,
        date TEXT,
        exercise TEXT,
        duration INTEGER,
        calories_burned INTEGER,
        FOREIGN KEY(userid) REFERENCES users(id)
    )
    ''')

    c.commit()
    return c

conn = con()
cur = conn.cursor()

# ---------- UI ----------
st.title("🏋️ FitTrack - Fitness Tracking App")

menu = st.sidebar.selectbox(
    "Main Menu",
    ["Register User", "Log Exercise", "View User Workouts", "View Users"]
)

# ---------- Register User ----------
if menu == "Register User":
    st.header("Register New User")

    name = st.text_input("Enter Name")
    age = st.number_input("Enter Age", min_value=1, max_value=100)
    gender = st.selectbox("Select Gender", ["Male", "Female", "Other"])

    if st.button("Register"):
        cur.execute(
            "INSERT INTO users(name, age, gender) VALUES (?, ?, ?)",
            (name, age, gender)
        )
        conn.commit()
        st.success(f"User **{name}** registered successfully!")

# ---------- Log Exercise ----------
elif menu == "Log Exercise":
    st.header("Log Exercise")

    user_id = st.number_input("Enter User ID", min_value=1)
    exercise = st.text_input("Exercise Name")
    duration = st.number_input("Duration (minutes)", min_value=1)
    calories = st.number_input("Calories Burned", min_value=1)

    if st.button("Save Exercise"):
        date = datetime.date.today().strftime('%Y-%m-%d')
        cur.execute(
            "INSERT INTO workouts(userid, date, exercise, duration, calories_burned) VALUES (?, ?, ?, ?, ?)",
            (user_id, date, exercise, duration, calories)
        )
        conn.commit()
        st.success("Exercise logged successfully!")

# ---------- View User Workouts ----------
elif menu == "View User Workouts":
    st.header("User Workout History")

    uid = st.number_input("Enter User ID", min_value=1)

    if st.button("View Workouts"):
        cur.execute("SELECT * FROM workouts WHERE userid=?", (uid,))
        data = cur.fetchall()

        if data:
            for row in data:
                st.write(
                    f"🆔 Workout ID: {row[0]} | 📅 Date: {row[2]} | 🏃 Exercise: {row[3]} | ⏱ Duration: {row[4]} mins | 🔥 Calories: {row[5]}"
                )
        else:
            st.warning("No workouts found for this user.")

# ---------- View Users ----------
elif menu == "View Users":
    st.header("Registered Users")

    cur.execute("SELECT * FROM users")
    users = cur.fetchall()

    for u in users:
        st.write(f"🆔 ID: {u[0]} | 👤 Name: {u[1]} | 🎂 Age: {u[2]} | ⚧ Gender: {u[3]}")