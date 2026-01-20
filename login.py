print('create an account')

user_name = input('enter user_name:')
password = input('enter password: ')

print('you logged in successfully! ')

username2 = input('enter user_name: ')
password2 = input('enter password: ')

if(password == password2  and user_name == username2):
  print('welcome back!')
else:
  print('invalid cridential ')
