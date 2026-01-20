number = int(input('enter a number'))

if(number % 2 != 0):
  print('weird')
elif(number % 2 == 0 and number >= 2 and number <= 5):
  print('not weird')
elif(number % 2 == 0 and number >= 6 and number <= 20):
  print('weird')
elif(number % 2 == 0 and number > 20):
  print('not weird')
