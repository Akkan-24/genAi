from typing import TypedDict

class Person(TypedDict):
    name:str
    age:int

new_person : Person ={'name':'Aman', 'age':21}

print(new_person)

person1=Person(name='abhishek', age= 22)
print(person1)