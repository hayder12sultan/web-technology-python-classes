def calculate_BMI():

    name = input('enter your name: ')
    print('welcome ' + name)
    gender = input('enter your gender: ')
    weight = float(input('enter your weight: '))
    height = float(input('enter your height: '))
    age = int(input('enter your age: '))

    BMI = weight / (height * height)
    print(name ,'your BMI is: ' , BMI)

calculate_BMI()
BMR = ''

def calculate_BMR():
    name = input('enter your name: ')
    print('welcome ' + name)
    gender = input('enter your gender: ')
    weight = float(input('enter your weight: '))
    height = float(input('enter your height: '))
    age = int(input('enter your age: '))

    if(gender == 'm'):
      BMR = (10 * weight)+(6.25 * height)-(5 * age)+ 5
      print(name ,'your BMR is: ' , BMR , 'calories')
    elif gender == 'f':
        BMR =(10 *weight)+(6.25 * height)-(5 * age) -16
        print(name ,'your BMR is: ' ,BMR , 'calories')
    else:
        print('invalid input!!')
calculate_BMR()