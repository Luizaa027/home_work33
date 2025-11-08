import sqlite3

conn = sqlite3.connect("university.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMATY KEY ,
    full_name TEXT NOT NULL,
    age INTEGER NOT NULL,
    group_id INTEGER ,
    FOREIGN KEY (group_id) REFERENCES Groups(id) ON DELETE SET NULL                                                   
    )
""") 

cursor.execute("""
    CREATE TABLE IF NOT EXISTS croup(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
     )
""") 

cursor.execute("""
    CREATE TABLE IF NOT EXISTS subject(
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL                     
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS grades(
    id INTEGER PTIMARY KEY,
    student_id INTEGER,
    subject_id INTEGER,                      
    grade REAL,           
    FOREIGN KEY (student_id) REFERENCES Students(id) ON DELETE CASCADE,
    FOREIGN KEY(subject_id) REFERENCES  Subject(id) ON DELETE CASCADE                                       
    )
""")

conn.commit()


class Students:
    def __init__(self,id,full_name, age, group_id):
        self.id = id 
        self.full_name = full_name 
        self.age = age 
        self.group_id = group_id 

    def save(self):
        cursor.execute(
            "INSERT INTO Students (id, full_name, age, group_id) VALUES (?, ?, ?, ?,)",
            ( self.id, self.full_name, self.age, self.group_id ))  
        conn.commit()

    @staticmethod
    def all():
        cursor.execute("SELECT * FROM Students")
        return [Students (*row) for row in cursor.fetchall()]

class Group:
    def __init__(self, id, name):
        self.id = id 
        self.name = name  

    def save(self):
        cursor.execute(
            "INSERT INTO Group (id, name) VALUES (?, ?)",
            (self.id, self.name)) 
        conn.commit()

    @staticmethod
    def all():
        cursor.execute("SELECT * FROM Group")
        return [Group (*row) for row in cursor.fetchall()]  

class Subject:
    def __init__(self,id, title):
        self.id = id 
        self.title = title 

    def save(self):
        cursor.execute(
            "INSERT INTO Subject (id, title) VALUES (?,?)",
            (self.id , self.title))    

    @staticmethod
    def all():
        cursor.execute("SELECT * FROM Subject")
        return [Subject (*row) for row in cursor.fetchall()]
    
class Grades:
    def __init__(self,student_id, subject_id, grade):
        self.student_id = student_id 
        self.subject_id = subject_id 
        self.grade = grade 

    def save(self):
        cursor.execute(
            "INSERT INTO Grades (student_id,subject_id,grade)",
            (self.student_id, self.subject_id, self.grade))  

    @staticmethod 
    def all():
        cursor.execute("SELECT * FROM Grades")

group1 = Group("Python") 
group1.save()

student1 = Students("Luiza", 21, 1)
student2 = Students("Nurai", 21, 1)
student1.save()
student2.save()

subject1 = Subject("month1")
subject2 = Subject("month2")
subject1.save()
subject2.save()

Grades(1, 1, 9.5)
Grades(1, 2, 8.0)
Grades(2, 1, 7.0)
Grades(2, 2, 6.5)

cursor.execute("""
    SELECT Sunject.name, AVG(Grades.grade)
    FROM Grades 
    JOIN Subject ON Grades.subject_id = Subject.id 
    GROUP BY Subject.id                               
""")
print("Средняя оценка каждого студента:")
for row in cursor.fetchall():
    print(row) 

cursor.execute("""
    SELECT Subject.name, AVG(Grades.grade)
    FROM Grade
    JOIN Subject ON Grades.subject_id = Subject.id
    GROUP BY Subject.id                                 
""")  
print("Средняя оценка по каджому предмету:")  
for row in cursor.fetchall():
    print(row)

cursor.execute("""
    SELECT s.name, AVG(g.grade)
    FROM Students s 
    JOIN Grades g ON s.id = g.students_id
    WHERE s.group_id IS NOT NULL
    GROUP BY s.id 
    HAVING AVG(g2.grade) > (
        SELECT AVG(g2.grade)
        FROM Grades d2
        JOIN Students s2 ON g2.student_id = s2.id
        WHERE s2.group_id = s.group_id
               )                                                                                    
""")    
print("Студенты с оценкой выше средней по группе:")
for row in cursor.fetchal():
    print(row)

cursor.execute("""
    CREATE VIEW IF NOT EXISTS ExcellentStudent AS 
    SELECT s.name AS stugent_name, AVG(g.grade)  
    FROM Students s 
    JOIN Grade g ON s.id = g.student_id
    GROUP BY s.id 
    HAVING AVG(g.grade) >= 8                                                     
""")    
print("Отличники:")
for row in cursor.fetchall("SELECT * FROM ExcellentStudents;"):
    print(row) 