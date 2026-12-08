
class Student:

    def __init__(self,name,id,course,marks,age):
        self.__name = name
        self.__id = id
        self.__course = course
        self.__marks = marks
        self.__age = age


    def display(self):
        print(f"name :{self.__name}")
        print(f"id :{self.__id}")
        print(f"course :{self.__course}")
        print(f"marks :{self.__marks}")
        print(f"age :{self.__age}")


    def get_id(self):
        return self.__id

    
    def set_name(self, name):
        self.__name = name

    def set_course(self, course):
        self.__course = course

    def set_age(self, age):
        self.__age = age

    def set_marks(self, marks):
        self.__marks = marks