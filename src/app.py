from flask import Flask, request, jsonify
app = Flask(__name__)

## ---------------Insert your code here---------------


if __name__ == "__main__":
    # Launch the Flask dev server
    app.run(host="localhost", debug=True)