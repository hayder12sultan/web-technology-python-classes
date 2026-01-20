#strings aren't mutable the values cant be changed 
name = 'hayder sultan'
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.swapcase())
print(name.find('s'))
print(name.rfind('a'))
print(name.index('h'))
print(name.count('a'))
print(name.startswith('hay'))
print(name.endswith('tan'))
print(name.replace('h','p'))
print(name.strip())
print(name.lstrip())
print(name.rstrip())
print(name.split(','))
print(name.rsplit(',', 1))
print(name.isalnum())
print(name.isdigit())
print(name.isalpha())
print(name.isupper())
print(name.islower())
print(name.isspace())
print(name.istitle())
print(name.format('hayder'))
print('hayder'.center(10 , '#'))
print('hayder'.ljust(10 , '#'))
print('hayder'.rjust(10 , '#'))
print('10'.zfill(5))

"""
HAYDER SULTAN
hayder sultan
Hayder sultan
HAYDER SULTAN
7
11
0
2
True
True
payder sultan
hayder sultan
hayder sultan
hayder sultan
['hayder sultan']
['hayder sultan']
False
False
False
False
True
False
False
hayder sultan
##hayder##
hayder####
####hayder
00010
"""