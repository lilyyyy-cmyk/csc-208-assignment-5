from flask import Flask, request, jsonify
from Registrar import Registrar 

app = Flask(__name__)
registrar = Registrar()

## ---------------Insert your code here---------------
@app.route('/')
def campus_simulator():
    return HOME_HTML
    
HOME_HTML = """
    <html><body>
        <div align="center">
        <h1>Campus Simulator</h1>
        <h2>Welcome to the Campus Simulator!</h2>
        <h3>Please Refer to the Options Below</h3><br>
        <form action="/input">
            Enter Your Name: <input type='text' name='username'><br>
            Enter
    </body></html>
    """

@app.route('/input')
def initial_input():
    username = request.args.get('username', '')
    
    return INPUT_HTML

INPUT_HTML = """
    <html><body>
        ...
    </body></html>
    """

@app.route('/create_student')
def create_student():
    sid = request.args.get('sid', None)
    name = request.args.get('name', None)

    if sid and name:
        try:
            success = registrar.create_student(sid, name)
            if success:
                return jsonify({
                    "status": "success",
                    "message": sid + "created"
                })
            else:
                return jsonify({
                    "status": "error",
                    "Message": sid + "not created"
                })
        except:
            return jsonify({
                "status": "error",
                "message": sid + "already exists"
            })
    else:
        return jsonify({
            "status": "error",
            "message": "missing arguments"
        })

if __name__ == "__main__":
    # Launch the Flask dev server
    app.run(host="localhost", debug=True)