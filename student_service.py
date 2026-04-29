from spyne import Application, rpc, ServiceBase, Integer, Unicode
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication
from wsgiref.simple_server import make_server

# In-memory data store (simulates a database)
students = {
    "CS001": {"name": "Priya Sharma", "marks": 87},
    "CS002": {"name": "Rahul Verma",  "marks": 74},
    "CS003": {"name": "Anjali Singh", "marks": 91},
}


class StudentMarksService(ServiceBase):
    """SOAP Web Service for Student Marks"""

    @rpc(Unicode, _returns=Integer)
    def getMarks(ctx, rollNo):
        """Returns marks for a given roll number. Returns -1 if not found."""
        student = students.get(rollNo)
        if student:
            return student["marks"]
        return -1

    @rpc(Unicode, Unicode, Integer, _returns=Unicode)
    def addStudent(ctx, rollNo, name, marks):
        """Adds a new student record. Returns a confirmation message."""
        if rollNo in students:
            return f"Error: Roll number {rollNo} already exists"
        if not (0 <= marks <= 100):
            return f"Error: Marks must be between 0 and 100"
        students[rollNo] = {"name": name, "marks": marks}
        return f"Student {name} added successfully with roll number {rollNo}"

    @rpc(Unicode, Integer, _returns=Unicode)
    def updateMarks(ctx, rollNo, marks):
        """Updates marks for an existing student. Returns a confirmation message."""
        if rollNo not in students:
            return f"Error: Roll number {rollNo} not found"
        if not (0 <= marks <= 100):
            return f"Error: Marks must be between 0 and 100"
        old_marks = students[rollNo]["marks"]
        students[rollNo]["marks"] = marks
        return f"Marks updated for {students[rollNo]['name']}: {old_marks} -> {marks}"

    @rpc(Unicode, _returns=Unicode)
    def deleteStudent(ctx, rollNo):
        """Deletes a student record by roll number."""
        if rollNo not in students:
            return f"Error: Roll number {rollNo} not found"
        name = students[rollNo]["name"]
        del students[rollNo]
        return f"Student {name} ({rollNo}) deleted successfully"

    @rpc(_returns=Unicode)
    def getAllStudents(ctx):
        """Returns all student records as a formatted string."""
        if not students:
            return "No students found"
        result = []
        for roll, info in sorted(students.items()):
            result.append(f"{roll}: {info['name']} | Marks: {info['marks']}")
        return "\n".join(result)

    @rpc(Integer, _returns=Unicode)
    def getTopStudents(ctx, threshold):
        """Returns all students whose marks are >= the given threshold."""
        result = [
            f"{roll}: {info['name']} | Marks: {info['marks']}"
            for roll, info in sorted(students.items())
            if info["marks"] >= threshold
        ]
        if not result:
            return f"No students found with marks >= {threshold}"
        return "\n".join(result)


# Create and register the SOAP Application
application = Application(
    [StudentMarksService],
    tns='student.marks.service',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

wsgi_app = WsgiApplication(application)

if __name__ == '__main__':
    port = 8000
    server = make_server('0.0.0.0', port, wsgi_app)
    print(f"SOAP Service running at : http://localhost:{port}")
    print(f"WSDL available at       : http://localhost:{port}/?wsdl")
    print("Press Ctrl+C to stop.")
    server.serve_forever()
