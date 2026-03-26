from flask import Flask, render_template, request
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form['name']
    email = request.form['email']

    print(f"Name: {name}, Email: {email}")

    return "Message received!"

if __name__ == '__main__':
    app.run(debug=True)