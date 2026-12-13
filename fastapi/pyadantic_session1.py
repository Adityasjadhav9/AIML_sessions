#pydantic is a most widely used data validation library
# in pydantic there is one class called base model which will ensure we are following it or not 
# before pydantic
class Student:
    def __init__(self,name:str,age:int,gpa:float):
        self.name = name 
        self.age = age 
        self.gpa = gpa
s= Student(name = 99,age = "ghfjdks",gpa = False)
print(s.name," ",s.age," ",s.gpa)

"""
In Pydantic, yes—by default, 
a bool field does coerce (True/False, 1/0, and "yes"/"no") into
an actual Python bool (True or False) during validation.

"""
#after pydantic

from pydantic import BaseModel

class Student(BaseModel):
    name:str
    age:int
    gpa:float

s1 = Student(name= "Aditya",age = 21,gpa=2.9)
print(s1)

print("-" * 20)

#s2 = Student(name = 99,age="twenty",gpa="hjjk") # now it shows error because of pydantic Base class
#print(s2)
"""
pydantic_core._pydantic_core.ValidationError: 2 validation errors for Student

name
  Input should be a valid string [type=string_type, input_value=99, input_type=int]
    For further information visit https://errors.pydantic.dev/2.14/v/string_type
age
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='twenty', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
gpa
  Input should be a valid number, unable to parse string as a number [type=float_parsing, input_value='hjjk', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/float_parsing  
"""

print("-"* 20)

#Real world approach,in API data will arrives in dictionary format
#(**raw_data) it unpack both keys and values
#(*raw_data) it unpacks keys only not values

raw_data={
    "name":"sham",
    "age":20 ,
    "gpa":3.5
}

s2 = Student(**raw_data)
print(s2)

print("-"*30)

raw_data1 = {
    "name":"sham",
    "age":"21",
    "gpa":"21.5"
}

s3 = Student(**raw_data1)
print(s3)
print(type(s3.name),type(s3.age),type(s3.gpa))

raw_data2 ={
    "name":"sham",
    "age":21.5,
    "gpa":"21.5"
}

#s4 = Student(**raw_data2)
#print(s4)
"""
age Input should be a valid integer, got a number with a fractional part [type=int_from_float, input_value=21.5, input_type=float]
For further information visit https://errors.pydantic.dev/2.14/v/int_from_float
"""
#print(type(s4.name),(s4.age),(s4.gpa))

print("-"*20)

#validationError

from pydantic import ValidationError

raw_data4 ={
    "name": 1234,
    "age":"Twenty"
}

try:
    s5 =Student(**raw_data4)
except ValidationError as e:
    print(f"Total number of errors found:{e.error_count()}")
    for err in e.errors():#(e.errors() can return the list of errors)
        print(f"Fields: {err['loc']}, Type:{err['type']}, Message{err['msg']}")

print("-"*20) 


"""
Q1.SMALL TEST 

Try writing the small product (Basemodel)in your notebook with fields:
product_id: int,name:str,price:float,in_stock:bool,
and test it with :

Valid coerced inputs(Product_id = "50",price="199.99",in_stock = "1").
a broken input inside try / except ValidationError as e: and print e.error_count().
"""
#Ans

from pydantic import BaseModel
from pydantic import ValidationError

class Product(BaseModel):
    product_id:int
    name: str
    price:float
    in_stock:bool

p1 = Product(product_id=123,name="chair",price=599.99,in_stock=True)
print("product details =",p1)

broken_data={
    "product_id":"50",
    "price":"199.99",
    "in_stock":"1"
}
try:
    p2 = Product(**broken_data)
except ValidationError as e:
    print(f"Total no of errors as e found {e.error_count()}")
    for err in e.errors():
        print(f"fields:{err['loc']},Types:{err['type']},Massage:{err['msg']}")

print("-"*20)

from pydantic import BaseModel,ValidationError

class Product1(BaseModel):
    product_id:int
    name:str

#Required and Non_nullable
#What happens when value is not provided in dict

value ={
    "product_id":"50"

}

try:
    p1 = Product1 (**value)
except ValidationError as e: 
    print(f"Total no of errors:{e.error_count()}")
    for err in e.errors():
            print(f"fields:{err['loc']},Types:{err['type']},Massage:{err['msg']}")

print("-"* 50)

#Required and Non_nullable
#What happens if value is None

value ={
    "product_id":"50",
    "name":None 
}

try:
    p1 = Product1 (**value)
except ValidationError as e: 
    print(f"Total no of errors:{e.error_count()}")
    for err in e.errors():
            print(f"fields:{err['loc']},Types:{err['type']},Massage:{err['msg']}")

print("-"*50)

from pydantic import BaseModel,ValidationError
class Product(BaseModel):
    product_id:int
    name: str|None
 
#Required and nullable
#What happens when value is not provided in dict
value ={
    "product_id":"50"

}

try:
    p1 = Product (**value)
    print(p1)
except ValidationError as e: 
    print(f"Total no of errors:{e.error_count()}")
    for err in e.errors():
            print(f"fields:{err['loc']},Types:{err['type']},Massage:{err['msg']}")

print("-"* 50)

#Required and nullable
#What happens if value is None

value ={
    "product_id":"50",
    "name":None 
}

try:
    p1 = Product (**value)
    print(p1)
except ValidationError as e: 
    print(f"Total no of errors:{e.error_count()}")
    for err in e.errors():
           print(f"fields:{err['loc']},Types:{err['type']},Massage:{err['msg']}")

print("-"* 50)
