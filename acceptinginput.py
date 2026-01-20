password = input('enter your password')

if(password.isdigit()):
  print('all you entered are digits')
elif(password.isalpha()):
  print('all are alphabetic')
elif(password.isupper()):
  print('all are upper case')
elif(password.lower()):
  print('all are lower')
else:
  print('password accepted')