from flask import Flask, render_template
app = Flask(__name__)
courses = {
    "Python": "OOP and Flask",
    "Excel": " Equations and if"
}
@app.route('/')
def home():
    return render_template ("home.html", courses = courses)
    
@app.route('/about')
def about():
    return render_template ("about.html")
@app.route('/contact')
def contact():
    return render_template ("contact.html")

@app.route('/login')
def login():
    return render_template ("contact.html")

if __name__ == '__main__':
    app.run(debug=True)