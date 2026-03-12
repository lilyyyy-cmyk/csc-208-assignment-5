# Campus Simulator: Flask Interface

In the previous assignment you designed the core object model for a simplified campus registration system. Your Student, Course, and Registrar classes represented the core entities of the system, while main.py provided a simple command-line interface that allowed a user to interact with that model.

In this assignment you will keep the same model and behaviors, but replace the command-line interface with a web interface built using Flask.

The most important idea in this assignment is that the core system logic should not change. The Student, Course, and Registrar classes you previously implemented should still be responsible for enforcing all rules and managing the system’s state. The Flask application simply provides another way for a user (or another program) to interact with that system.

Earlier in the course, the interface was the terminal. In this assignment, the interface will be HTTP routes served by a Flask application.

This mirrors how real software systems are designed. The internal model manages data and rules, while different interfaces (e.g., command-line tools, GUIs, web services) interact with that model through clearly defined methods.

## Learning Goals

This assignment is designed to reinforce several ideas that have been developing throughout the course:

* separating program logic from user interfaces
* understanding how HTTP routes act as an interface layer
* returning structured JSON responses that can be used by other programs
* reusing an existing object-oriented design in a new context

Your Flask routes will act as a thin layer that receives requests, calls methods on the Registrar object, and returns results.

---

## Requirements

**Required Classes**

You must reuse the same three core classes from the previous assignment:

* Student
* Course
* Registrar

> Note: These are the classes you built in HW 2 and used again in HW 3. These are not the updated classes that we used for HW 4. You will not need the additional functionality of inheritance, polymorphism, or encapsulation for this assignment. 

You may make improvements or corrections to these classes if needed, but their overall design and responsibilities should remain the same.

The logic for enrollment, dropping students, and managing system state must remain inside these classes, not inside your Flask routes.

### Flask Application

You will create a Flask application that exposes the same functionality previously provided through the command-line menu.

Your Flask application should be placed in a separate file (for example app.py). The application should create a single in-memory instance of the Registrar class that all routes use to manage the system.

For this assignment, no persistence is required. The system may exist entirely in memory. Restarting the server will reset the system state.

### Landing Page

The root route (/) should display a simple HTML page containing forms for each supported operation.

Each form should submit to the appropriate route using the action attribute. These forms allow a user to interact with the system from a browser, but the responses themselves will be returned as JSON.

For example, the landing page might include forms for actions such as:

* creating a student
* creating a course
* enrolling a student
* dropping a student
* viewing students
* viewing courses

Each form should contain the input fields required for that operation.

The landing page does not need to display the results. Its purpose is simply to provide a convenient way to send requests to your routes.

### Required Behaviors

Your Flask interface must support the same behaviors required in the previous assignment:

* add students
* remove students
* add courses
* remove courses
* enroll a student in a course
* drop a student from a course
* view the list of students
* view the list of courses

Each operation should correspond to a separate route in your Flask application.

Your routes should extract input values from the request, call the appropriate method on the Registrar, and return the result.

### JSON Responses

All routes (except the landing page) must return JSON responses.

These responses should be structured in a way that allows automated tests to verify that the operation succeeded. In general, each response should include at least:

* a "status" field indicating "success" or "error"
* a "message" describing the result
* any relevant data produced by the operation

For example, a successful operation might return something like:

```json
{
  "status": "success",
  "message": "student created",
  "student_id": "S100"
}
```

An error might return:
```json
{
  "status": "error",
  "message": "course is full"
}
```

Your JSON responses should be created using Flask’s `jsonify()` function. The example success above could be generated as follows in a Python route function:

```python
return jsonify({
        "status": "success",
        "message": "student created",
        "student_id": "S100"
    })
```

These structured responses will allow the instructor’s test scripts to interact with your server and verify that it behaves correctly. Review the provided tests if you are uncertain what should be returned. 

### Route Behavior

Each route should follow the same general pattern:

* Receive input from the request.
* Call the appropriate method on the Registrar.
* Return a JSON object describing the result.

Your routes should not reimplement the system rules. If a course is full or a student does not exist, the Registrar class should determine that outcome.

The route simply reports the result.

---

## Deliverables

Submit the following:

* Your updated Student, Course, and Registrar class files
* Your Flask application file (for example app.py)
* The HTML landing page defined in the root route
* Clear comments where appropriate
* Code should pass all tests - in order to even run the tests, you will need to have the web app up and running. Then try to run the tests.

Your application should run using the standard Flask development server.

## What I’m Looking For

Your submission will be evaluated based on:
* Correct reuse of the existing object model
* Clear separation between Flask routes and system logic
* Proper use of JSON responses
* Correct handling of the required behaviors
* Clean and readable code

The most important goal of this assignment is demonstrating that your existing object-oriented model can be reused behind a different interface.

> A note on order - it is HIGHLY RECOMMENDED that you work on the routes that create students and courses before working on the other methods. All tests rely on the ability to create courses and students to check if they were successfully enrolled, etc. Similarly, work on enroll BEFORE drop - the tests must successfully enroll a student in a course before it can test if they were sucessfully dropped from the course.