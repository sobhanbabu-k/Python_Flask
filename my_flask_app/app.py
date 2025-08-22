from flask import Flask

# Create Flask app
app = Flask(__name__)

# Define a route
@app.route("/")
def home():
    return "Hello, Flask!, I am Sobhan , Your User"

@app.get("/movie")
def movie_name():
    return "HHVM"

@app.get("/movie/<name>")
def movie_name_with_param(name):
    return f"Movie name is {name}"  

@app.post("/movie/<name>")
def movie_name_with_param_post(name):
    return f"Movie name is {name} (POST method)"

if __name__ == "__main__":
    app.run(debug=True)