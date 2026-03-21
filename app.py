f"""rom flask import Flask

app = Flask(__name__)"""

def add(x, y):
    return x + y

def multiply(x, y):
    return x * y

""" app = Flask(__name__)
@app.route('/')
def home():
    return "Hello, World! This is a simple Flask app with CI/CD pipeline."
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) """