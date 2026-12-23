print("-"*50)
#Q11
from pydantic import BaseModel,Field,ValidationError
class Student(BaseModel):
    student_id: int = Field(ge= 0)
    age:int = Field(ge=18,le=30)

s= Student(student_id="123",age="30")
print(s)

print("-"*50)
#Q12
from pydantic import BaseModel, Field, ValidationError

class Product(BaseModel):
    price: float = Field(gt=0, le=1000)

try:
    p1 = Product(price=1)
    print(p1)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err["loc"],"-->",err["msg"])

print("-"*50)
#Q13
from pydantic import BaseModel,Field,ValidationError
class Training(BaseModel):
    batch_size: int = Field(ge=0,multiple_of=8)

t = Training(batch_size=16)
print(t)

print("-"*50)
#Q14
from decimal import Decimal
from pydantic import BaseModel,Field,ValidationError
class Payment (BaseModel):
    amount:Decimal = Field(ge=0,max_digits=7,decimal_places=2)

p = Payment(amount=15543.54)
print(p)

print("-"*50)
"""
#Q15
from pydantic import BaseModel, Field, ValidationError

class Model(BaseModel):
    score: float = Field(
        gt=0,
        le=1,
        allow_inf_nan=False
    )

values = [0.5, 0, 1.5, 1]

for value in values:
    try:
        m = Model(score=value)
        print(value, "Valid")
    except ValidationError:
        print(value, "Invalid")
"""


print("-"*50)
#Q16
from typing import Annotated
from pydantic import BaseModel,StringConstraints

Rmvspaces = Annotated[str,StringConstraints(strip_whitespace= True,min_length= 3)] 
class User(BaseModel):
    name: Rmvspaces

u = User(name="  adi  ")
print(u)

print("-"*50)
#Q17
from typing import Annotated
from pydantic import BaseModel, StringConstraints

UpperName = Annotated[
    str,
    StringConstraints(to_upper=True)
]

class User(BaseModel):
    name: UpperName

u1 = User(name="aditya")

print(u1)
print(u1.name)

print("-"*50)

#Q18
from typing import Annotated
from pydantic import BaseModel,StringConstraints
upper_patt = Annotated[str,StringConstraints(to_upper=True,pattern=r"^[A-Z]{2}-\d{3}$")]

class Player(BaseModel):
    roll_no:upper_patt

u = upper_patt("AB-123")
print(u)

p1 = Player(roll_no="AB-123")
print(p1)

print("-"*50)

#Q19

from typing import Annotated
from pydantic import BaseModel, StringConstraints, ValidationError

NameVal = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=3
    )
]

class Employee(BaseModel):
    name: NameVal

try:
    e1 = Employee(name=" Aditya ")
    print(e1)
except ValidationError as e:
    print(e.error_count())

print("-"*50)

#Q20
from typing import Annotated
from pydantic import BaseModel,StringConstraints
RmvSpcUpc = Annotated [str,StringConstraints(strip_whitespace=True,to_upper=True,min_length=4)]
class Account(BaseModel):
    username:RmvSpcUpc

a1 = Account(username="  AdiTya ")
print(a1)
print(a1.username)

print("-"*50)

#Q21
from typing import Annotated
from pydantic import BaseModel,Field

class Student(BaseModel):
    name:str 
    marks: list[int] = Field(max_length=5,min_length=2)

s = Student(name="adi",marks=[70,45,35])
print(s)

print("-"*50)

#Q22
from typing import Annotated
from pydantic import BaseModel,Field,StringConstraints
prob = Annotated[float,Field(ge=0,le=1,allow_inf_nan=False)]

class Prediction(BaseModel):
    probability:list[prob] = Field(min_length=2,max_length=4)

p = Prediction(probability=[0.1,0.2,0.3,0.2])
print(p)

print("-"*50)
#Q23
from typing import Annotated
from pydantic import BaseModel, Field, ValidationError
class Course(BaseModel):
    subjects: list[str] = Field(min_length=2,max_length=4)

try:
    c1 = Course(subjects=["Python"])
    print(c1)
except ValidationError as e:
    print(e.error_count())

print("-"*50)
#Q24

from typing import Annotated
from pydantic import BaseModel,Field,StringConstraints


class FootballPlayer (BaseModel):
    name: str
    skills:list[str] = Field(min_length=2,max_length=4,repr=False)

f = FootballPlayer(name="Aditya",skills=["attacking","deffending","winger","Midfild"])
print(f)
print(f.skills)

print("-"*50)
#Q25
from pydantic import BaseModel,Field

class StrictUser (BaseModel):
    user_id: int = Field(strict=True,frozen=False)

s = StrictUser(user_id= 123)
print(s)

print("-"*50)
#Q26

from pydantic import BaseModel,Field

class BankAccount(BaseModel):
    account_id: int = Field(frozen=True)
    balance: float 

b = BankAccount(account_id= "123",balance="12345.54")
print(b)

try:
    b.account_id = 202
except ValidationError as e:
    print(e)
#b.account_id = 12 --> whenever we are trying to change it shows error
#print(b)

print("-"*50)
#Q27

from pydantic import BaseModel,Field,ValidationError
class FrxMod(BaseModel,frozen= True):
    name:str
    age: int 
f = FrxMod(name="Aditya",age= 22)
print(f)

try:
    f.age=23
except ValidationError as e:
    print(e)

print("-"*50)
#Q28

from pydantic import BaseModel,ValidationError,Field

class User(BaseModel):
    username:str
    password:str = Field(exclude=True)

u = User(username="Adityajadhav",password="hgfdsghjk")
print(u)
print(u.password)
print(u.model_dump())

print("-"*50)
#Q29
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int

s1 = Student(name="Aditya", age=22)

data = s1.model_dump()

print(type(data))
print(data)

print("-"*50)
#Q30

from pydantic import BaseModel,Field
class LoginSession (BaseModel):
    username:str
    session_id:int
    api_key:str = Field(exclude=True)

l = LoginSession(username="Adityajs",session_id=234,api_key="fhdfkjww")
print(l)
print(l.api_key)
print(l.model_dump())


