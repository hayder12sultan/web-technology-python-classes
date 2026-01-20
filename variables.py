#variables in python

name = 'hayder'
is_student = True
salary = 0
pi = 3.14
nums = [1, 2, 3]
point = (1, 2)
person = {"name": "Alice", "age": 25}



#determined at run time

x = 5
x = "Hello"  # Now x is a string

# variable names are case sensetive

name2 = "hayder"
Name2 = "sultan"
print(name2)  # Alice
print(Name2)  # Bob

#multiple variables assignment
a,b,c = 1,3,5
print(a)

#global variables 

x = 100
def show():
    print(x)

show()  

#local variables

def display():
    y = 5  
    print(y)

display()


#if we want to modify a global variable inside a function 

x = 10

def update():
    global x
    x = 20

update()
print(x)

#type conversion
number1 = 10
print(float(number1))
print(str(number1))
print(type(int('1000')))

