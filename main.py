import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print(arr)
print(type(arr))
'''access array elements'''

print(arr[1])
'''slicing arrays'''

print(arr[1:4])
'''check datatype of array'''
print(arr.dtype)
'''creating arrays with defined data types'''

arr1 = np.array([1, 2, 3, 4, 5], dtype='S')
print(arr1.dtype)
'''numpy array shape'''

arr2 = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

print(arr2.shape)
'''NUMPY ARITHMATIC OPERATIONS'''

a = np.arange(9, dtype=np.float64).reshape(3, 3)
print("First array: ")
print(a)
print('\n')

b = np.array([10, 10, 10])
print("second array: ")
print(b)
print('\n')

print("add the two arrays: ")
print(np.add(a, b))
print('\n')
print("subtracr the two arrays: ")
print(np.subtract(a, b))
print('\n')
print("multiply the two arrays: ")
print(np.multiply(a, b))
print('\n')
print("divide the two arrays: ")
print(np.divide(a, b))
print('\n')
'''sort in ascending order'''

data_type = [('name', 'S15'), ('class', int), ('height', float)]
students_details = [('James', 5, 48.5), ('Nail', 6, 52.5), ('paul', 5, 42.10),
                    ('pitt', 5, 40.11)]

students = np.array(students_details, dtype='data_type')
print("original array: ")
print(students)
print("Sort by height: ")
print(np.sort(students, order='height'))

# Create a base class Animal and derived class Dog that inherits speak() method.


class Animal:

  def __init__(self, name):
    self.name = name

  def speak(self):
    speak = f"{self.name } makes a sound"


class Dog(Animal):

  def speak(self):
    return f"{self.name} barks"


animal = Animal("Generic Animal")
print(animal.speak())
dog = dog("bolt")
print(dog.speak('WOOF'))

# Create a base class Person and derived class Student with additional marks attribute.

# Create a base class Shape and derived classes Square and Triangle.

# Demonstrate multiple inheritance using two parent classes.

# Demonstrate multilevel inheritance (Grandparent → Parent → Child).
