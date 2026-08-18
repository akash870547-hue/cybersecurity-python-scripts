import json 
import time
from datetime import datetime
#

#Decorator

def logger(func):
    def wrapper(*args, **kwargs):
        print(f"\n[LOG] function {func.__name__} called at {datetime.now()}")
        result = func(*args, **kwargs)
        print("[LOG] function finished\n")
        return result 
    return wrapper

#Generator 

def id_generator():
    num = 1000
    while True:
        yield num
        num +=1


id_gen = id_generator()

#Base class

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def Display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

#derived class

class student(Person):
    school = "Cyber Academy "
    def __init__(self,name,age,course):
        super().__init__(name,age)
        self.course = course
        self.__id = next(id_gen) #encapsulation

    def get_id(self):
        return self.__id 

    def display(self):
        super().display()
        print(f"course: {self.course}") 
        print(f"ID : {self.__id}")  

#Manager class

class StudentManager:

    def __init__(self):

        self.students = []

    @logger
    def add_student(self):

        name = input("enter nae:")
        age = int(input("enter age:"))
        course = input("enter the course:")

        Student = student(name,age,course)

        print("student added successfully!")

    @logger
    def view_students(self):

        if not self.students:
            print("No student found ")
            return 
        for s in self.students:
            print("----------") 
            s.display

    @logger 
    def save_to_fil(self):

        data = []
        for s in self.students:

            data.append({
                "name": s.name,
                "age": s.age,
                "course": s.course,
                "id": s.get_id()
            }) 

        with open("students.json", "w") as f:
            json.dump(data, f, indent=4)
        print("data saved!")
    @logger 
    def load_from_file(self):
        try:
            with open("student.json") as f:

                data = json.load(f)

                for item in data:

                    s = student(
                        item["name"],
                        item["age"],
                        item["course"]
                    )
                    self.students.append(s)

            print("Data loaded!")

        except FileNotFoundError:
            print("file Not found!")                                

#utility function

def slow_print(text):

    for char in text:
        print(char,end="",flush=True)
        time.sleep(0.02)
    print()    

#main mainu 
# 

def main():

        manager = StudentManager()

        while True:
            slow_print("""==========================
                            Student Management CLI
                       ===============================
                       1. Add student 
                       2.View students
                       3.save data 
                       4. load data
                       5. Exit
                       """)
            choice = input("select options: ")

            if choice =="1":
                manager.add_student()
            elif choice == "2":
                manager.view_students()
            elif choice == "3":
                manager.save_to_file()
            elif choice == "4":
                manager.load_from_file()
            elif choice == "5":
                print("exiting.....")
                break
            else:
                print("invalid choice ")


 #entry point
 # 
if __name__ == "__main__":
    main()               
