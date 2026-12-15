#11
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int

s = Student(name="Aditya", age="21")

print(s.age)
print(type(s.age))

#12
from pydantic import BaseModel

class Product(BaseModel):
    price: float
    in_stock: bool

p = Product(price="199.5", in_stock="1")

print(p.price)
print(type(p.price))
print(p.in_stock)

#13
#from pydantic import BaseModel

#class Student(BaseModel):
#    name: str

#data = {"name": 123}
#s = Student(**data)
#print(s)
"""

#14
from pydantic import BaseModel

class Student(BaseModel):
    name: str | None

s = Student(name=None)
print(s)

"""
#15
from pydantic import BaseModel

class Student(BaseModel):
    name: str | None = None

s = Student(name="aditya")

print(s)

#16
from pydantic import BaseModel

class Employee(BaseModel):
    name: str
    age: int

e = Employee(name="Ram", age='9')
print(e)
print(type(e.age))

#17
from pydantic import BaseModel

class Product(BaseModel):
    product_id: int
    name: str

data = {
    "product_id": "101",
    "name": "Laptop"
}
p = Product(**data)
print(p)
#18
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int

s = Student(name="Aditya",age = 23)
print(s)

#19
from pydantic import BaseModel

class Employee(BaseModel):
    name: str | None 

e = Employee(name = None)
e1 = Employee(name = "Aditya")
print(e)
print(e1)

#20
from pydantic import BaseModel,ValidationError

class Student(BaseModel):
    name: str
    age: int

data = {
    "name": "Aditya",
    "age": "21"
}

try:
    s = Student(**data)
except ValidationError as e:
    print(f"No of errors found in {e.error_count()}")

#21
from pydantic import BaseModel
class Employee(BaseModel):
    employee_id:int
    name:str
    salary:float
e = Employee(employee_id=123,name="Aeditya",salary=100000000000.99)
print(e)

#22
from pydantic import BaseModel
class Product(BaseModel):
    product_id:int
    price:float
    in_stock:bool

p = {
    "product_id" :"50",
    "price" : "199.99",
    "in_stock" : "1"
}
p= Product(**p)
print(type(p.product_id))
print(type(p.price))
print(type(p.in_stock))

#23
class Student(BaseModel):
    name:str
    age:int
    gpa:float

s_data ={
    "name":"Aditya",
    "age":23,
    "gpa":9.99
}
s=Student(**s_data)
print(s)

#24
from pydantic import BaseModel,ValidationError

class Student(BaseModel):
    name:str
    age:int
    gpa:float

data = {
    "name": 123,
    "age": "twenty",
    "gpa": "hello"
}

try:
    s = Student(**data)

except ValidationError as e:
    print(f"Total no if errors found {e.error_count()}")
    for err in e.errors():
        print(F"fields :{err['loc']},Type:{err['type']}, Message:{err['msg']}")

#25
from pydantic import BaseModel,ValidationError
class Product(BaseModel):
    product_id:int
    name:str

p_data={
    "product_id":123
}

try :
    p = Product(**p_data)
except ValidationError as e:
    print(f"Total no of errors found{e.error_count()}")
    for err in e.errors():
        print(f"fields:{err['loc']},Type{err['type']},Massage{err['msg']}")


print("-" * 20)      
#26
from pydantic import BaseModel, ValidationError

class Employee(BaseModel):
    employee_id: int
    name: str | None

# Test 1
data1 = {
    "employee_id": "101"
}

try:
    e1 = Employee(**data1)
    print(e1)

except ValidationError as e:
    print("Test 1 Error:", e.error_count())

# Test 2
data2 = {
    "employee_id": "102",
    "name": None
}

try:
    e2 = Employee(**data2)
    print("Test 2:", e2)

except ValidationError as e:
    print("Test 2 Error:", e.error_count())

print("-" * 20)

#27

from pydantic import BaseModel

class Student(BaseModel):
    student_id: int
    name: str | None = None

# Test 1
data1 = {
    "student_id": 101
}

s1 = Student(**data1)
print(s1)

# Test 2
data2 = {
    "student_id": 102,
    "name": None
}

s2 = Student(**data2)
print(s2)

# Test 3
data3 = {
    "student_id": 103,
    "name": "Aditya"
}

s3 = Student(**data3)
print(s3)

print("-" * 20)
#28
from pydantic import BaseModel,ValidationError
class Product(BaseModel):
    product_id: int
    name: str
    price: float

data = {
    "product_id": "abc",
    "name": 123,
    "price": "hello"
}
try:
    p1=Product(**data)
    print(p1)
except ValidationError as e:
    print(f"Total no of errors {e.error_count()}")
    for err in e.errors():
        print(f"filds:{err['loc']},Type{err['type']},Massage{err['msg']}")

print("-" * 20)

#29
from pydantic import BaseModel
class Student(BaseModel):
    student_id: int
    name: str
    age: int
    gpa: float
    email: str | None = None

data = {
    "student_id": "101",
    "name": "Aditya",
    "age": "21",
    "gpa": "3.5"
}

s1 = Student(**data)
print(s1)
print("Student ID:", type(s1.student_id))
print("Name:", type(s1.name))
print("Age:", type(s1.age))
print("GPA:", type(s1.gpa))
print("Email:", s1.email)

print("-" * 20)
print("-" * 20)


#30
from pydantic import BaseModel,ValidationError
class Product(BaseModel):
    product_id: int
    name: str
    price: float
    quantity: int
    in_stock: bool
    description: str | None = None

# Test 1: Valid Product
data1 = {
    "product_id":123,
    "name":"chair",
    "price":499.99,
    "quantity":1000,
    "in_stock":True
}

try:
    p1 = Product(**data1)
    print(p1)
except ValidationError as e:
    print(e)

print("-" * 40)

data2 = {
    "product_id":"abc",
    "name":123,
    "price":"hello",
    "quantity":"five",
    "in_stock": "xyz"
}
try:
    p2 = Product(**data2)
except ValidationError as e:
    print(f"Total no of errors found:{e.error_count()}")
    for err in e.errors():
        print(f"fields:{err['loc']},Type{err['type']},Massage{err['msg']}")

print("-" * 40)

#Test 3: Product Without Description

data3= {
    "product_id":102,
    "name":"torch",
    "price":199.99,
    "quantity":100,
    "in_stock":True,
}
try:
    p3 = Product(**data3)
except ValidationError as e:
    print(e)
