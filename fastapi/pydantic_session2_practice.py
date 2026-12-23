print("-"*50)
from pydantic import BaseModel,ValidationError, Field

class Product(BaseModel):
    product_id: int = Field(default="abc",validate_default=True)

try:
     Product()
except ValidationError as e:
     print(e.errors()[0]["msg"])

print("-"*50)

from pydantic import BaseModel, Field

class Student(BaseModel):
    name: str
    marks: list[int] = Field(default_factory=list)

s1 = Student(name="Adi")
print(s1)

print("-"*50)

from pydantic import BaseModel, Field
class Prompt(BaseModel):
    text: str
    user_id: str = Field(...,description="now user_is is reqiuired")
p = Prompt(text="Hello",user_id="abc")
print(p)

print("-"*50)

from pydantic import BaseModel, Field

class ModelData(BaseModel):
    model_name: str = "gpt"
    attribute_val: str = Field(default_factory=lambda data: data["model_name"])

a = ModelData()
print(a)

from uuid import UUID, uuid4
from pydantic import BaseModel

class Request(BaseModel):
    request_id: UUID = Field(default_factory=uuid4)

r1 = Request()
r2 = Request()

print(r1.request_id == r2.request_id)

print("-"*50)

#Q21
from pydantic import BaseModel,ValidationError
class Employee(BaseModel):
    employee_id: int
    name: str = "Aditya"

#Test 1
e1 = Employee(employee_id="123")
print(e1)

#Test2
e2 = Employee(employee_id="123",name="rahul")
print(e2)

#Test3
try:
    e3 = Employee(employee_id="123",name=None)
    print(e3)
except ValidationError as e:
    print(f"Total errors found {e.error_count()}")
    for err in e.errors():
        print(f"firlds:{err['loc']},Type:{err['type']},Massage:{err['msg']}")
print("-"*50)

#Q22
from pydantic import BaseModel
class Student(BaseModel):
    student_id: int
    name: str | None = None

s1 = Student(student_id= 123)
s2 = Student(student_id=124,name=None)
s3 = Student(student_id=125,name="Aditya")

print(s1)
print(s2)
print(s3)

print("-"*50)
#Q23
from pydantic import BaseModel,ValidationError
class Product(BaseModel):
    product_id: int = Field(default="abc",validate_default=True)

try:
    p1 = Product()
    print(p1)
except ValidationError as e:
    print(e.errors()[0]["msg"])

print("-"*50)

#Q24
from uuid import UUID ,uuid4
from pydantic import BaseModel
class User(BaseModel):
    user_id: UUID = Field(default_factory=uuid4)
    name: str 

u1 = User(name="Shambhu")
u2 = User(name="Vaishnav")
print(u1)
print(u2)
print(u1.user_id == u2.user_id)

print("-"*50)

#Q25
from datetime import datetime , UTC
import time
from pydantic import BaseModel, Field

class Student(BaseModel):
    name:str
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

s1 = Student(name="ad")
time.sleep(4)
s2 = Student(name="sj")

print(s1.created_at)
print(s2.created_at)

print(s1.created_at == s2.created_at)

print("-"*50)

#Q26

from pydantic import BaseModel,Field
class Student(BaseModel):
    name: str
    subjects: list[str] = Field(default_factory=list)

s1 = Student(name="aditya")
s2 = Student(name='Jadhav')

s1.subjects.append("Python")
s2.subjects.append("SQL")

print(s1.subjects)
print(s2.subjects)

print("-"*50)

#Q27

class Product(BaseModel):
    product_id: int
    name: str = Field(description="Product name")
    price: float = Field(description="Product price")

p1 = Product(product_id=12431,name="chair",price=499.99)
print(p1)

print(p1.model_json_schema())

print("-"*50)

#Q28
from pydantic import BaseModel,ValidationError,Field
class Prompt (BaseModel):
    text: str
    user_id: str = Field(..., description="Caller user ID")
    value: str | None = Field(default=None)
#Test 1
try:
    p1 = Prompt(text="Adi",value="expensive")
    print(p1)
except ValidationError as e:
    print(f"Total no of errors found: {e.error_count()}")

#Test 2
p2 = Prompt(text='Aditya',user_id="adbsxdjdj")
print(p2)

print("-"*50)
#Q29

class ModelData(BaseModel):
    model_name: str
    version: int = 1
    attribute_val: str = Field(default_factory=lambda data:f"{data['model_name']}:{data['version']}")

m1 = ModelData(model_name="gpt")
m2 = ModelData(model_name="llama",version=2)

print(m1.attribute_val)
print(m2.attribute_val)

print(m1)
print(m2)

print("-"*50)

#Q30
from datetime import datetime,UTC
from uuid import UUID ,uuid4
import time
from pydantic import BaseModel,ValidationError,Field
class LLMChatRequest (BaseModel):
    prompt: str

    model:str = "gpt-4o-mini"
    temperature : float = 0.7

    max_tokens: int | None = None

    stop_sequences:list[str]=Field(default_factory=list)

    trace_id : UUID=Field(default_factory=uuid4)

    created_at: datetime = Field(default_factory=lambda:datetime.now(UTC))

#request 1
L1 = LLMChatRequest(prompt="nothing Software ")

#request 2
L2 = LLMChatRequest(prompt="Apple software ")

L1.stop_sequences.append("step by step")
L2.stop_sequences.append("line by line")

print("Request 1:")
print(L1)

print("-"*20)
print("Request 2:")
print(L2)

print("-"*20)
print(L1.stop_sequences)
print(L1.stop_sequences)


print("-"*20)

print(L1.trace_id == L2.trace_id)

#Q31
from pydantic import BaseModel,ValidationError
class Employee (BaseModel):
    employee_id: int
    name: str = "Rahul"
    department: str = "IT"

e1 = Employee(employee_id= 129)
print(e1)
e2 = Employee(employee_id= 130,name="Aditya")
print(e2)
try:
    e3 = Employee(employee_id= 123,department= None)
    print(e3)
except ValidationError as e:
    print(f"Total no of errors found : {e.error_count()}")

print("-"*50)
#Q32
from pydantic import BaseModel,ValidationError,Field
class Product(BaseModel):
    product_id: int
    name: str = "Laptop"
    price: float = 50000.0

p1 =Product(product_id= 9994234)
print(p1)

p2 = Product(product_id= 56748392,name="mouse")
print(p2)

try:
    p3 = Product(product_id=3098763,price= None)
    print(p3)
except ValidationError as e:
    print(f"Total no of errors found :{e.error_count()}")
    for err in e.errors():
        print(f"Filds:{err['loc']},Type:{err['type']},Massage{err['msg']}")

print("-"*50)
#Q33
from pydantic import BaseModel,Field
class Meeting (BaseModel):
    meeting_id: int
    title: str
    meeting_time: datetime = Field(default_factory= lambda: datetime.now(UTC))

m1 = Meeting(meeting_id= 343,title="disuction on project")
print(m1)
print(m1.meeting_time)

print("-"* 50)

#Q34
from pydantic import BaseModel
from datetime import datetime,UTC
class User (BaseModel):
    username: str
    created_at: datetime = Field(default_factory=lambda :datetime.now(UTC))

u1 = User(username="adityajadhav")
print(u1)
print(u1.created_at)

#Q35
from pydantic import BaseModel,Field
class Course (BaseModel):
    course_name: str
    topics: list[str] = Field(default_factory=list)

c1 = Course(course_name="Python")
c2 = Course(course_name="SQL",topics=['integ','floting','sheet','minem','maxm'])
print(c1 )
print(c2)

#Q36

class FootballPlayer (BaseModel):
    name: str
    positions: list[str] = Field(default_factory=list)

f1 = FootballPlayer(name="Adity")
f2 = FootballPlayer(name="aj",positions=['right striker','last stoper',"center defence"])

print(f1)
print(f2)

print("-"* 50)
#37

class Employee (BaseModel):
    name: str
    details : dict[str,str]

e1 = Employee(name= "Aditya",details={
    "city": "karad",
    "Department":"it"
})

print(e1)

print("-"* 50)
#Q38
from pydantic import BaseModel
class Product(BaseModel):
    product_name: str
    prices: dict[str,float]

p1 = Product(product_name="mobile",prices={
    "india": 40000.99,
    "USA":39000.99,
    "uk":380000.99
})

print(p1)
print(p1.prices)

#Q39
