from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Service A - VERSION 1.1 Updated!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
