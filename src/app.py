from flask import Flask, request, jsonify
import sys

sys.path.append(r"C:\Users\laf28\OneDrive\Documents\GitHub\002-2-intro-objects-lilyyyy-cmyk\src")

from Registrar import Registrar 

app = Flask(__name__)

## ---------------Insert your code here---------------
@app.route('/create_student')
def create_student():
    sid = request.args.get('sid', None)
    name = request.args.get('name', None)

    if sid and name:
        try:
            success = registrar.create_student(sid, name)
            if success:
                return jsonify({
                                'status': 'Success',
                                'message': sid 'created'
                })
            else: "Error"
        except:
            return "Error - Already Exists"
    else:
        return "Error - Missing Argument"

if __name__ == "__main__":
    # Launch the Flask dev server
    app.run(host="localhost", debug=True)