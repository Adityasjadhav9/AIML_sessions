#Q21
def student_details(name: str,age: int,marks: float)->tuple[str,int,float]:
    return name,age,marks
s1 = student_details("aditya",23,99.99)
print(s1)
print("-"*40)

#Q22
def show_skills(items:list[str])->None:
    for item in items:
        print(item)

show_skills(["aditya","shivaji","jadhav"])
print("-"*40)

#Q23
def product_details(details:dict[str,int])->dict[str,int]:
    for product,price in details.items():
        print(product,"-->",price)

product_details({
    "chair":270,
    "table":230
})
print("-"*40)

#Q24
def process_id(items:str|int)->None:   
    print(items)
    print(type(items))
process_id("Aditya")
process_id(123)
print("-"*40)

#Q25
def welcome_user(item:str|None=None)->None:
    if item is not None:
        print("hello",item)
    else:
        print("Hello Student")
welcome_user()
welcome_user(None)
print("-"*40)

#Q26
def process_data(items:tuple[int,int,str],values:set[bytes])->tuple[tuple[int,int,str],set[bytes]]:
    return items,values

print(process_data((1,2,"adi"),{b"a",b"b"}))
print("-"*40)

#27
from collections.abc import Iterable
def reverse_items(items:Iterable[str])->list[str]:
    return list(items)[::-1]
print(reverse_items(["python","sql","pydantic"]))
print("-"*40)

#Q28
def set_role(name:str,role:Iterable["admin","editor","viewer"])->str:
    return f"{name} has the role of {role}"
print(set_role("aditya","admin"))
print("-"*40)

#Q29
from enum import Enum
class Role(Enum):
    ADMIN = "admin"
    EDITOR = "editor"
    VIEWER = "viewer"
def assign_role(user: str, role: Role) -> str:
    return f"{user}: {role.name}, {role.value}"
print(assign_role("Aditya", Role.ADMIN))
print("-"*40)

#30
class Person:

    def __init__(self, name: str):
        self.name = name

def get_person_name(person: Person) -> str:
    return person.name

p1 = Person("Aditya")

print(get_person_name(p1))
print("-"*40)

#Q31
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    marks: float

s = Student(name = "Aditya",age =23,marks="99.99")
print(s)
print("-"*40)

#Q32
from pydantic import BaseModel
class Product(BaseModel):
    product_id: int
    price: float
    in_stock: bool

p1 = Product(product_id="50",price="199.99",in_stock="1")
print(p1)
print(p1.product_id)
print(p1.price)

print(p1.in_stock)
print("-"*40)

#Q33

from pydantic import BaseModel,ValidationError
class Employee (BaseModel):
    name: str
    age: int
    salary: float

data={
    "name":"aditya",
    "age":23,
    "salary":"frgehwjk"
}
try :
    e1 = Employee(**data)
    print(e1)
except ValidationError as e:
    print("total no of errors found",e.error_count())
    for err in e.errors():
        print(f"from:{err['loc']},type:{err['type']},Massage:{err['msg']}")
print("-"*40)

#Q34
from pydantic import BaseModel
class Product (BaseModel):
    product_id: int
    name: str | None 

try:
    p1= Product(product_id= 123)
    print(p1)
except ValidationError as e:
    print(e.error_count())

p2 = Product(product_id=1234,name=None)
print(p2)

p3 = Product(product_id=12,name="fgiywf")
print(p3)
print("-"*40)

#Q35
from pydantic import BaseModel
class User (BaseModel):
    user_id: int
    name:str="Aditya"

u1 = User(user_id= 123)
u2 = User(user_id= 123,name="Rahul")

print(u1)
print(u2)
try:
    u3 = User(user_id= 123,name=None)
    print(u3)
except ValidationError as e:
    print(e.error_count())
print("-"*40)

#Q36
from pydantic import BaseModel,ValidationError,Field
class Student(BaseModel):
    name: str = Field (description =  "Student name")
    student_id: int = Field(...,description="Student ID")
    marks: float | None=None

s1 = Student(name="aditya",student_id= 123,marks=99.99)
print(s1)
print("-"*40)

#Q37
from pydantic import BaseModel,Field
class Product (BaseModel):
    product_id: int = Field(default="ABC",validate_default= True)

try:
    p1 = Product()
    print(p1)
except ValidationError as e:
    print("errors",e.error_count())
    print(e.errors())
print("-"*40)

#Q38
from uuid import UUID,uuid4
from pydantic import BaseModel,Field
class Request(BaseModel):
    username: str
    request_id: UUID = Field(default_factory=uuid4)

r1 = Request (username="Aditya")
print (r1)


r2 = Request (username="Bob")
print (r2)

print(r1 != r2)
print("-"*40)

#Q39
from datetime import datetime,UTC
import time
from pydantic import BaseModel,Field
class User(BaseModel):
    name: str
    created_at: datetime = Field(default_factory=lambda:datetime.now(UTC))

u1 = User(name="Aditya")
print(u1)

u2 = User(name="bob")
print(u2)

print(u1.created_at == u2.created_at)
print("-"*40)

#Q40
from pydantic import BaseModel
class Aware(BaseModel):
    model_name: str
    version: int= Field (default =1)
    model_info: str = Field(default_factory=lambda data :f"{data['model_name']}:{data['version']}")

a = Aware(model_name="aditya",version=88)
print(a)
print("-"*40)

#Q41
from pydantic import BaseModel, Field

class Training(BaseModel):
    training_id: int = Field(gt=0, le=1000)
    batch_size: int = Field(gt=0, multiple_of=8)
    learning_rate: float = Field(
        gt=0,
        le=1,
        allow_inf_nan=False
    )

t1 = Training(
    training_id=101,
    batch_size=32,
    learning_rate=0.001
)

print(t1)
print("-"*40)

#Q42
from decimal import Decimal
from pydantic import BaseModel,Field
class Payment(BaseModel):
    payment_id: int
    amount: Decimal = Field(ge=0,max_digits=8,decimal_places=2)

p = Payment(payment_id= 1234,amount= 139999.99)
print(p)
print(type(p.amount))

#Q43
from typing import Annotated
from pydantic import BaseModel,Field,StringConstraints
ClerarSpaces = Annotated[str,StringConstraints(strip_whitespace=True,min_length=3)]
RollUP = Annotated[str,StringConstraints(to_upper=True,pattern="^[A-Za-z]{2,5}-\d{3}$")]
class Student (BaseModel):
    name: ClerarSpaces
    roll_no: RollUP

s1 = Student(name=" aDity",roll_no="Ad-134")
print(s1)

#Q44
from typing import Annotated
from pydantic import BaseModel,Field,ValidationError,StringConstraints,PositiveInt
probval = Annotated[float,Field(ge=0,le=1,allow_inf_nan=True)]

class MLModel(BaseModel):
    request_id:PositiveInt
    class_prob:list[probval] = Field(min_length=2,max_length=4)
    embedding:list[probval]= Field(min_length=3,max_length=4,repr=False)

m1 = MLModel(request_id=12,class_prob=[0.1,0.33,0.54],embedding=[0.9,0.99,0.56])
print(m1)
print(m1.embedding)

#Q45
from pydantic import BaseModel,Field,StringConstraints,ValidationError
class User(BaseModel):
    user_id: int = Field(strict=True,frozen=True)
    name:str
    api_key: str = Field(exclude=True)

u1 = User(user_id= 123,name="Aditya",api_key="gfhdj")
print(u1)
print(u1.api_key)
print(u1.model_dump())

try:
    u1.user_id=12345
    print(u1.user_id)
except ValidationError as e:
    print(e)
print("-"*50)
#Q46
from typing import Annotated
from datetime import datetime ,UTC
import time
from pydantic import BaseModel,Field,StringConstraints
rmvwhitespace = Annotated[str,StringConstraints(strip_whitespace=True,min_length=3)]
class Student(BaseModel):
    student_id: int = Field(strict=True,ge=0)
    name: rmvwhitespace
    age: int = Field(ge=18,le=30)
    subjects:list[str] = Field(default_factory=[])
    marks:dict[str,int]= Field(default_factory={})
    crreated_at:datetime = lambda:datetime.now(UTC)

s1 = Student(student_id=123,name="Aditya",age=23,subjects=["python","sql"],marks={"python":"35","SQL":36})
print(s1)

try:
    s1 = Student(student_id=123,name="Aditya",age=23,subjects=["python","sql"],marks={"python":"35","SQL":36})
    print(s1)
except ValidationError as e:
    print("total error count",e.error_count())
    for err in e.errors():
        print(err['loc'],"-->",err["msg"])
print("-"*50)

#Q47
from datetime import datetime ,UTC
from typing import Literal
from typing import Annotated
from pydantic import BaseModel,PositiveInt,StringConstraints,Field
RemoveSpaces = Annotated[str,StringConstraints(strip_whitespace=True)]
class Employee (BaseModel):
    employee_id:PositiveInt
    name:RemoveSpaces
    email: str|None = None
    department:Literal["IT","HR","FINANCE"]
    skills: list[str] =Field(default_factory=list)
    salry:float = Field(ge=0)
    joining_date : datetime= Field(default_factory=lambda:datetime.now(UTC))
    password: str = Field(repr= False,exclude=True)

e = Employee(
    employee_id= 123,
    name= "Aditya",
    department="IT",
    skills=["data scientist"],
    salry= 99999999.99,
    password= "Aditya3567")
print(e)
print(e.password)
print(e.model_dump())
print("-"*50)

#Q48
from typing import Annotated
from uuid import UUID,uuid4
from pydantic import BaseModel,Field
from datetime import datetime,UTC
ProbVal = Annotated[
    float,
    Field(ge=0, le=1, allow_inf_nan=False)
]

class ExperimentRun (BaseModel):
    experiment_name: str
    run_id:UUID = Field(default_factory=uuid4)
    parent_run_id: str| None= None
    learning_rate: float = Field(ge= 0 ,le= 1)
    batch_size: int = Field(ge=0,multiple_of=8)
    metrics: dict [str,float]= Field(default_factory=dict)
    class_prob: list[probval] = Field(min_length=2,max_length=4)
    created_at: datetime = Field(default_factory=lambda:datetime.now(UTC))

e1 = ExperimentRun (
    experiment_name="fast run",
    learning_rate=0.8,
    batch_size= 32,
    metrics={"straight":9.8},
    class_prob=[0.5,0.6,0.7]

)

e2 = ExperimentRun (
    experiment_name="slow run",
    learning_rate=0.9,
    batch_size= 16,
    metrics={"zick zack":5.5},
    class_prob=[0.2,0.1,0.8]
    
)

print(e1)
print(e2)
print(e1.created_at)
print(e2.created_at)
print(e1.created_at==e2.created_at)

print("-"*50)

#Q49
from datetime import datetime,UTC
from typing import Literal
from typing import Annotated
from pydantic import BaseModel,PositiveInt,StringConstraints,Field,ValidationError
WhitSpaces = Annotated[str,StringConstraints(strip_whitespace=True,to_upper=True,min_length=4)]

class UserRegistration(BaseModel):
    user_id: PositiveInt = Field(strict=True)
    username:WhitSpaces
    email: str
    age: int = Field(ge=18,le=60)
    role :Literal["admin", "editor" ,"viewer"]
    skills: list[str] = Field(default_factory=list)
    profile: dict[str,str] = Field(default_factory=dict)
    password: str = Field (repr= False,exclude=True)
    creaed_at: datetime = Field(default_factory=lambda:datetime.now(UTC))

u = UserRegistration(
    user_id= 3567,
    username="aditya jadhav",
    email="adityajadhav@3567",
    age= 23,
    role="admin",
    password="08012024"
)

print(u)

try:
    u1 = UserRegistration(
    user_id= 3567,
    email="adityajadhav@3567",
    age= 17,
    role="admin",
    password="08012024"
    )

    print(u1)
except ValidationError as e:
    print("total no of errors found ",e.error_count())
    for err in e.errors():
        print({err["loc"]},{err["type"]},{err["msg"]})

print("-"*50)

#Q50
from datetime import datetime,UTC
from typing import Annotated
from uuid import UUID,uuid4
from pydantic import BaseModel,Field,ValidationError,StringConstraints,PositiveInt
RmvSpaces =Annotated[str,StringConstraints(strip_whitespace=True,min_length=3)]
ProbVal = Annotated[
    float,
    Field(
        ge=0,
        le=1,
        allow_inf_nan=False
    )
]
class MLTrainingRequest(BaseModel):
    request_id: UUID =Field (default_factory=uuid4)

    experiment_name:RmvSpaces

    model_name: str

    version: int = 1

    model_info: str = Field(
        default_factory= lambda data:
        f"{data['model_name']}:{data['version']}"
    )

    learning_rate:float = Field (ge=0,le=1,allow_inf_nan=False)

    batch_size: PositiveInt = Field(multiple_of=8)

    epochs: int = Field (ge=1,le=100)

    class_prob : list[probval]= Field(min_length=2,max_length=4)

    metrics:dict[str,float] = Field (default_factory=dict)

    tags: list[str] = Field (default_factory=list)

    created_at:datetime = Field(default_factory= lambda:datetime.now(UTC))

    api_key:str = Field(repr= False,exclude=True)

m1 = MLTrainingRequest(
    experiment_name=" Fast Training ",
    model_name="Fast run",
    learning_rate= 0.6,
    batch_size= 16,
    epochs= 9,
    class_prob=[0.4,0.6,0.5],
    api_key= "fdfvffdfv"
)
print(m1)

m2 = MLTrainingRequest(
    experiment_name="Slow Training",
    model_name="bert",
    version=2,
    learning_rate=0.005,
    batch_size=16,
    epochs=20,
    class_prob=[0.4, 0.6],
    api_key="secret456"
)

print(m2)
print(m1.request_id != m2.request_id)
print(m1.model_dump())

try:

    r3 = MLTrainingRequest(
        experiment_name="AB",
        model_name="gpt",
        learning_rate=2.0,
        batch_size=10,
        epochs=150,
        class_prob=[1.5],
        api_key="secret"
    )

except ValidationError as e:

    print("Total errors:", e.error_count())

    for err in e.errors():

        print(
            "Field:", err["loc"],
            "| Type:", err["type"],
            "| Message:", err["msg"]
        )