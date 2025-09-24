from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, DevOps Task 2 with Jenkins!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
