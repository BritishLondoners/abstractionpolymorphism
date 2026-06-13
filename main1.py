# import necessary packages
from abc import ABC, abstractmethod
# create a base class
class Animal(ABC):

    # abstract method to be implemented by subclasses
    def move(self):
        pass

# sub classes inheriting from the base class
class Human(Animal):
    def move(self):
        print("I can walk and run.")

class Snake(Animal):

    def move(self):
        print("I can crawl.")

class Dog(Animal):
     
     def move(self):
          print("I can bark and run.")

class Lion(Animal):

    def move(self):
        print("I can roar and run.")

#Driver code
R = Human()
R.move()

K = Snake()
K.move()

R = Dog()
R.move()

K = Lion()
K.move()