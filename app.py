from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database and table if not exists
def init_db():
    conn = sqlite3.connect('contacts.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Contact form route
@app.route('/contact', methods=['POST'])
def contact():
    name = request.form['name']
    email = request.form['email']

    # Connect to database
    conn = sqlite3.connect('contacts.db')
    cursor = conn.cursor()

    # Insert data into table
    cursor.execute('INSERT INTO contacts (name, email) VALUES (?, ?)', (name, email))

    conn.commit()
    conn.close()

    print(f"Name: {name}, Email: {email}")

    return "Message received and saved to database!"

# Run app
if __name__ == '__main__':
    init_db()  # Create DB when app starts
    app.run(debug=True)