from flask import Flask, request, jsonify
from Registrar import Registrar 

app = Flask(__name__)
registrar = Registrar()

## ---------------Insert your code here---------------
@app.route('/')
def campus_simulator():
    return HOME_HTML
    
HOME_HTML = """
    <html><body style='background-color:LightSteelBlue'>
        <div align="center">
        <h1 style="border:2px solid MidnightBlue; color: MidnightBlue;
          font-family: 'Copperplate', fantasy;">Campus Simulator</h1>
        <h2 style="background-color:MidnightBlue; color: SkyBlue;
          font-family: 'Copperplate', fantasy;">Welcome to the Campus Simulator!</h2>
        <h3 style="background-color:MidnightBlue; color: SkyBlue;
          font-family: 'Copperplate', fantasy;">Please Refer to the Options Below:</h3><br>
        
        <h4 style="border:2px solid MidnightBlue; color: MidnightBlue;
          font-family: 'Copperplate', fantasy;">Create Student:</h4>
        <form style="background-color:MidnightBlue; color: SkyBlue;
          font-family: 'Verdana'; action="/create_student;">
            Enter Your Student ID: <input type='text' name='sid'><br>
            Enter Your Name: <input type='text' name='name'><br>
            <input type='submit' value='Create'>
        </form>
        
        <h4 style="border:2px solid MidnightBlue; color: MidnightBlue;
          font-family: 'Copperplate', fantasy;">Create Course:</h4>
        <form style="background-color:MidnightBlue; color: SkyBlue;
          font-family: 'Verdana'; action="/create_course">
            Enter Course Code: <input type='text' name='code'><br>
            Enter Course Title: <input type='text' name='title'><br>
            Enter Capacity of Course: <input type='text' name='capacity'><br>
            <input type='submit' value='Create'>
        </form>

        <h4 style="border:2px solid MidnightBlue; color: MidnightBlue;
          font-family: 'Copperplate', fantasy;">Enroll Student:</h4>
        <form style="background-color:MidnightBlue; color: SkyBlue;
          font-family: 'Verdana'; action="/enroll">
            Student ID: <input type='text' name='sid'><br>
            Course Code: <input type='text' name='code'><br>
            <input type='submit' value='Enroll'>
        </form>

        <h4 style="border:2px solid MidnightBlue; color: MidnightBlue;
          font-family: 'Copperplate', fantasy;">Drop Student:</h4>
        <form style="background-color:MidnightBlue; color: SkyBlue;
          font-family: 'Verdana'; action="/drop">
            Student ID: <input type='text' name='sid'><br>
            Course Code: <input type='text' name='code'><br>
            <input type='submit' value='Drop'>
        </form>

        <h4 style="border:2px solid MidnightBlue; color: MidnightBlue;
          font-family: 'Copperplate', fantasy;">View Students:</h4>
        <form style="background-color:MidnightBlue; color: SkyBlue;
          font-family: 'Verdana'; action="/view_students">
            <input type='submit' value='View Students'>
        </form>

        <h4 style="border:2px solid MidnightBlue; color: MidnightBlue;
          font-family: 'Copperplate', fantasy;">View Courses:</h4>
        <form style="background-color:MidnightBlue; color: SkyBlue;
          font-family: 'Verdana'; action="/view_courses">
            <input type='submit' value='View Courses'>
        </form>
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
                    "message": sid + " created"
                })
            else:
                return jsonify({
                    "status": "error",
                    "Message": sid + " not created"
                })
        except ValueError as e:
            return jsonify({
                "status": "error",
                "message": str(e)
            })
    else:
        return jsonify({
            "status": "error",
            "message": "missing arguments"
        })
    
@app.route('/create_course')
def create_course():
    code = request.args.get('code', None)
    title = request.args.get('title', None)
    capacity = request.args.get('capacity', None)

    if code and title and capacity:
        try:
            success = registrar.create_course(code, title, int(capacity))
            if success:
                return jsonify({
                    "status": "success",
                    "message": code + " created"
                })
            else:
                return jsonify({
                    "status": "error",
                    "message": code + " not created"
                })
        except ValueError as e:
            return jsonify({
                "status": "error",
                "message": str(e)
            })
    else:
        return jsonify({
            "status": "error",
            "message": "missing arguments"
        })
    
@app.route("/enroll")
def enroll():
    sid = request.args.get('sid', None)
    code = request.args.get('code', None)

    if sid and code:
        try:
            success = registrar.enroll(sid, code)
            if success:
                return jsonify({
                    "status": "success",
                    "message": sid + " enrolled in course " + code
                })
            else:
                return jsonify({
                    "status": "error",
                    "message": sid + " not enrolled course " + code
                })
        except ValueError as e:
            return jsonify({
                "status": "error",
                "message": str(e)
            })
    else:
        return jsonify({
            "status": "error",
            "message": "missing arguments"
        })
    
@app.route('/drop')
def drop():
    sid = request.args.get('sid', None)
    code = request.args.get('code', None)

    if sid and code:
        try:
            success = registrar.drop(sid, code)
            if success:
                return jsonify({
                    "status": "success",
                    "message": sid + " dropped from course " + code
                })
            else:
                return jsonify({
                    "status": "error",
                    "message": sid + " was not enrolled in course " + code
                })
        except ValueError as e:
            return jsonify({
                "status": "error",
                "message": str(e)
            })
    else:
        return jsonify({
            "status": "error",
            "message": "missing arguments"
        })
    
@app.route('/remove_student')
def remove_student():
    sid = request.args.get('sid', None)

    if sid:
        success = registrar.remove_student(sid)
        if success:
            return jsonify({
                "status": "success",
                "message": sid + " removed"
            })
        else:
            return jsonify({
                "status": "error",
                "message": sid + " not found"
            })
    else:
        return jsonify({
            "status": "error",
            "message": "missing arguments"
        })
    
@app.route('/remove_course')
def remove_course():
    code = request.args.get('code', None)

    if code:
        success = registrar.remove_course(code)
        if success:
            return jsonify({
                "status": "success",
                "message": code + " removed"
            })
        else:
            return jsonify({
                "status": "error",
                "message": code + " not found"
            })
    else:
        return jsonify({
            "status": "error",
            "message": "missing arguments"
        })

@app.route('/view_students')
def view_students():
    students = registrar.get_students()
    return jsonify({
        "status": "success",
        "students": [
            {"id": s.id, "name": s.name,
             "courses": [c.get_code() for c in s.get_courses()]}
             for s in students
        ]
    })

@app.route('/view_courses')
def view_courses():
    courses = registrar.get_courses()
    return jsonify({
        "status": "success",
        "courses": [
            {"code": c.get_code(), "title": c.get_title(),
             "capacity": c.get_capacity(),
             "enrolled": len(c.get_students())}
             for c in courses
        ]
    })

if __name__ == "__main__":
    # Launch the Flask dev server
    app.run(host="localhost", debug=True)