# list methods and rules 

students = ['hana', 'yabkal','dawa', 400 , True]
print(students[0].upper())

names = list ()
print(len(names))
names = ['hayder', 10 , False , 32,4]
print(len(names))

#negitive indexing

print(names[-4]) 

#unpacking 

first , second , *third  = names
print(first)
print(second)
print(third)

#slicing 
 
print(names[2:4])
print(names[2:])
print(names[-4:-1])

# editing list 
names[0] = 'yabkal'
print(names)

#checking if nember is found
print('yabkal' in names)

#adding items in list
names.append('hayder')

print(names)

# inserting items in spacific index

names.insert(0 , 10)
print(names)


print(names.pop())

#copying list
new_list = names.copy()
print(new_list)

#deleting items by index
del names[0]
print(names)

#joinig two lists 
numbers = [12,3,4,5,6,8,9]
another_list = numbers + names
another_list = numbers.extend(names)
print(another_list)

# counting items inside list 
# print(another_list.count())

#getting the index of specific item
index = names.index('yabkal')
print(index)

#reverse a list 


#creating different lists

numbers_list = [1,2,3,4,5,7,8,9]
fruits_list = ['apple','mango','banaba']
mixed_list = ['apple','mango','banaba',1,2,3,4]
print(numbers_list)
print(fruits_list)
print(mixed_list)

# lists are mutable the values of the items inside them can change over time 

