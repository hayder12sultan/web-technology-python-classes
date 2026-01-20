#there are two loops in python while and for loop
#while condition: statement
count = 1
while count <= 5:
  if count == 4:
    break #the program stops 
  print(count, end=',')
  count = count +1

else:
  print('the loop is done')


#break stop the execution 
#continue jumps the current iteration 


#for loop  for x in collection (dic , set , list):
  # 

#this loop prints the numbers from 1 to 10
for x in range (1,11):
  print(x)


# prints the sum of odd numbers from 1 to 10
start = 1
end = 10
jump = 2
sum = 0
for numbers in range (start, end, jump):
    sum = sum + numbers
print(sum)




#printing 
value = int(input('enter a number'))
for x in range (0, value +1):
  print(x * x)


