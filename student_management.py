import os
class Student:
    def __init__(self, sid, name, age, course, marks):
        self.sid = sid
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks
        self.grade, self.avg = self.cal_grade_avg()

    def cal_grade_avg(self):
        total = sum(self.marks.values())
        maxi = len(self.marks) * 100
        per = (total / maxi) * 100
        self.avg = total / len(self.marks)

        if per >= 90:
            self.grade = "A+"
        elif per >= 80:
            self.grade = "A"
        elif per >= 70:
            self.grade = "B+"
        elif per >= 60: 
            self.grade = "B"
        elif per >= 50:
            self.grade = "C"
        elif per >= 40:
            self.grade = "D"
        else:
            self.grade = "F"
        return self.grade, self.avg

    def display_student(self):
        print(f"Student Id:{self.sid}")
        print(f"Student Name:{self.name}")
        print(f"Student age:{self.age}")
        print(f"Student course:{self.course}")
        print(f"Student marks:{self.marks}")
        print(f"Student grade:{self.grade}")
        print(f"Student average:{self.avg}")
        print()


class StudentManager():
    count = 1

    def __init__(self):
        self.stuobj = {}

    def get_alpha_value(self, message, field_name):
        while True:
            value = input(message)
            if not value.replace(" ", "").isalpha():
                print(f"{field_name} must be in letters")
                continue
            return value

    def get_num_value(self, mini, maxi, f_name, message):
        while True:
            try:
                numvalue = int(input(message))
                if numvalue < mini or numvalue > maxi:
                    print(f"invalid {f_name}...")
                    continue
            except ValueError:
                print(f"{f_name} must be in number...")
                continue
            return numvalue

    def get_id(self):
        searchid = input("Enter Student Id: ")
        if searchid in self.stuobj:
            return searchid
        else:
            print(f"No student found with {searchid} student id")
            return None

    def add_student(self):
        sid = "S" + str(StudentManager.count)
        name = self.get_alpha_value("Enter Student Name : ", "Name")
        age = self.get_num_value(15, 70, "Age", "Enter Student age : ")
        course = self.get_alpha_value("Enter Student course : ", "Course")

        marks = {}
        subjects = ["python", "maths", "java", "datascience", "sql"]
        for sub in subjects:
            marks[sub] = self.get_num_value(0, 100, "Marks", f"Enter Student Marks for {sub}:")

        StudentManager.count += 1
        self.stuobj[sid] = Student(sid, name, age, course, marks)
        print("Student added successfully...")

    def display_all_students(self):
        if self.stuobj:
            for student in self.stuobj.values():
                student.display_student()
        else:
            print("No student there...")

    def search_student(self):
        val = self.get_id()
        if val is None:
            pass
        else:
            self.stuobj[val].display_student()

    def update_student(self):
        uid = self.get_id()
        if uid is None:
            return
        print("What do you want to update?")
        print("1.Course\n2.Marks\n3.Name")

        ch = self.get_num_value(1, 3, "choice", "choice must be in between 1 to 3 : ")
        s = self.stuobj[uid]

        if ch == 1:
            s.course = self.get_alpha_value("Enter Course:", "Course")
            print("Course updated Successfully...")

        elif ch == 2:
            print("Which subject do you wanna update?")
            print("python\nmaths\njava\ndatascience\nsql")
            cs = self.get_alpha_value("Enter the subject you want to update", "subject")
            cs = cs.lower()

            if cs not in s.marks.keys():
                print("Subject unavailable or does not exist")
            else:
                s.marks[cs] = self.get_num_value(0, 100, "Marks", f"Enter Student marks for {cs}:")
                s.grade, s.avg = s.cal_grade_avg()
                print("Marks updated successfully..")
        else:
            s.name = self.get_alpha_value("Enter name:", "Name")
            print("Name updated successfully...")
    
    def delete_student(self):
        duid = self.get_id()
        
        if duid is None:
            return 
        
        print(f"Are you sure that you want to delete student with {duid} student id")
        print("Choice can be:\n1.yes\n2.No") 
        dch = self.get_num_value(1,2,"choice","Enter your choice number")
        
        if dch==1:
            del self.stuobj[duid]
            print("Student successfully deleted..")
            
        else:
            print("Operation cancelled...")
            
    def students_statistics(self):
        averages=[student.avg for student in self.stuobj.values()]
        if averages:
            havg = max(averages)
            lavg = min(averages)
            cavg = sum(averages)/len(averages) 
            tstud = len(self.stuobj)
        
            print("----- STUDENTS STATISTICS -----")
            print(f"HIGHEST AVERAGE : {havg}")
            print(f"LOWEST AVERAGE : {lavg}")
            print(f"CLASS AVERAGE : {cavg}")
            print(f"TOTAL STUDENT : {tstud}")
        else:
            print("No Student there")
    
    def con(self):
        print()
        input("Press Enter to continue.. ")
        
    def save_to_file(self):
        try:
            with open("students.txt","w") as file:
                for s in self.stuobj.values():
                    items = [f"{k}={v}" for k,v in s.marks.items()]
                    marks_text=";".join(items) 
                
                    line=f"{s.sid}|{s.name}|{s.age}|{s.course}|{marks_text}"                
                    file.write(line + "\n")
            return True        
        except OSError:
            print("file can't be saved...")
            return False        
                
    def load_to_prg(self):
        largest = 0
        try:
            with open("students.txt", "r") as file:
                for line in file:
                    line = line.strip()
                    if line == "":
                        continue
                    try:
                        sid, name, age, course, marks_text = line.split("|")

                        marks = {}
                        for item in marks_text.split(";"):
                            pair = item.split("=")
                            marks[pair[0]] = int(pair[1])

                        self.stuobj[sid] = Student(sid, name, int(age), course, marks)

                        number = int(sid[1:])
                        if number > largest:
                            largest = number
                    except (ValueError, IndexError):
                        print("Skipped a damaged line in file")
        except FileNotFoundError:
            pass

        StudentManager.count = largest + 1
        
        
# main programme        
manager = StudentManager()
manager.load_to_prg()
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("====MENU====")
    print("1.Add Student")
    print("2.Display Student")
    print("3.Search Student")
    print("4.Update Student")
    print("5.Delete Student")
    print("6.Statistics")
    print("7.Exit\n")
    
    sch=manager.get_num_value(1,7,"Choice","Enter your choice : ")
    os.system('cls' if os.name == 'nt' else 'clear')
    if sch==1:
        print("Enter some details...")
        manager.add_student()
    elif sch==2:
        print("===Student details===")
        manager.display_all_students()
    elif sch==3:
        print("===Search student===")
        manager.search_student()
    elif sch==4:
        print("===Update Student===")
        manager.update_student()
    elif sch==5:
        print("===Delete Student===")
        manager.delete_student()
    elif sch==6:
        manager.students_statistics()
    else:
        print("Are you sure?")
        print("Choice can be:\n1.yes\n2.No") 
        ech = manager.get_num_value(1,2,"choice","Enter your choice number : ")
        if  ech==1:
            result = manager.save_to_file()
            if result==True:
                print("file saved successfully")
                print("Programme Exited")
                break
            else:
                print("Exit without saving? Data will be lost.")
                print("Choice can be:\n1.yes\n2.No") 
                cch=manager.get_num_value(1,2,"choice","Enter your choice number: ")
                
                if cch==1:
                    print("Program Exited")
                    break
    manager.con()
