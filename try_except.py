
try:
  name = int(input('enter your name:'))
  print(name)
except:
  print('please try again !')
else:
  print('nothing wrong ')
finally:
  print('the program stops here!')