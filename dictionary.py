student = {
    "name": "hayder",
    "age": 200,
    "course": "Computer Science",
    "skills": ['html','cpp','python']
}

# length of the dictionary
print(len(student)) 

# accessing the element of the dictionary
print(student['skills']) 
#adding new element to dictionary key always need to be unique

student['lastname'] = 'sultan'
print(student)

#modifying dictionary
student['lastname'] = 'mohammed'
print(student)

#checking element in the list checks if the key exsists
print('name' in student)

#removing items from the list
student.pop('age')
print(student)

#displaying the keys of the dictionary
print(student.keys())

#displaying the values of the dictionary
print(student.values())

#

