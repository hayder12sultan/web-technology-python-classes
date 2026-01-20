class Animal:
  def sound(self):
    print('this is the parent class ')

class Dog (Animal):
  def sound(self):
     super().sound()
     print('this is a dog class')

class Cat (Animal):
  def sound(self):
    print('this is a cat class ')

dog = Dog()
cat =Cat()
animal = Animal()

animal.sound()
dog.sound()
cat.sound()