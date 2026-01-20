class Student:
  def __init__(self , name):
    self.name = name

  def greet(self):
    return f"hello {self.name}"
  def __str__(self):
    return f'hello {self.name}'

print(type(Student))
student_object = Student("hayder") # creating object in python 
print(student_object.greet())


class Flight:
  def __init__(self):
    self.destination = destination
    self.departure = departure
    self.passenger = []
  def add_passenger(self , name , passport_no):


class Passengers:
  def __init__(self , name , passport_no):
    self.name = name
    self.passport_no = passport_no