import app.db.connection db

class StudentService:
    students = []
    def __init__(self):
        db.execute("SELECT * FROM contacts")
        students = db.fetchall()
        if len(students) > 0:
            StudentService.students = students
    
    def getStudent(self):
        return StudentService.students
    
    def addStudent(self, data):
        StudentService.students.append(data)
        
