# Numeric constraints
from decimal import Decimal
from pydantic import BaseModel, ValidationError, Field

class TrainingPydantic(BaseModel):
    id:int = Field(gt=0,le=1000) #gt = grater than ,le = less than
    batch_size: int = Field(gt=0,multiple_of=8)
    learning_rate: float = Field (gt=0.0,le=1.0,allow_inf_nan= False)
    budget_used: Decimal = Field(gt = 0,max_digits=8,decimal_places=2)

#valid
t = TrainingPydantic(id=10,batch_size=32,learning_rate=0.001,budget_used = 150.50),
print(t)

#invalid
try:
    t1 = TrainingPydantic(id=10,batch_size= 16,learning_rate=2.0,budget_used=66.99)
    print(t1)
except ValidationError as e:
    print(e.error_count()) 
    for err in e.errors():
        print(err['loc'],"->",err['msg'])

print("-"*50)

#string constraints

from typing import Annotated
from pydantic import BaseModel,Field,ValidationError,StringConstraints

CleanStringConstraint = Annotated[str,StringConstraints(strip_whitespace= True,min_length= 1)] 
RollNumberVal = Annotated[str,StringConstraints(strip_whitespace=True,
to_upper=True,pattern=r"^[A-Za-z]{2,5}-\d{3}$")]
#AB-123

class BWTClass(BaseModel):
    name: CleanStringConstraint
    roll_no:RollNumberVal

#valid senario

b = BWTClass(name=" Ram ",roll_no="AB-123")
print(b)

#invalid scenario
try:
    b1= BWTClass(name=" f ",roll_no="ab-56789")
    print(b1)
except ValidationError as e:
    print("toala errors found",e.error_count())
    for err in e.errors():
        print(err['loc'],err['type'],err["msg"])

print("-"*50)

#List Constraints
from typing import Annotated
from pydantic import BaseModel,Field,ValidationError,PositiveInt

ProbVal = Annotated[float,Field (ge=0.0,le=1.0,allow_inf_nan=False)]
class NewClass(BaseModel):
    request_id : PositiveInt
    class_prob:list[ProbVal]=Field(min_length=2,max_length=4)
    embedding:list[ProbVal]=Field(min_length=3,max_length=4,
    repr=False)
#repr = false 
# meaning of repr = represent
"""
repr=False hides embedding when you print(n) so huge lists 
don't jumble your output.The data is still stored normally, 
so you can still access it directly with n.embedding,
it just not represent it when you print(n) because of repr=False.

if repr=True then embedding is not hides when you print(n)

EX.we can use it for password we can say repr = false
"""
# valid
n = NewClass(request_id=101,class_prob=[0.2,0.3],embedding=[0.96,0.79,0.99,0.77])
print(n)
print(n.embedding)

c =n
print(c)
print(c.embedding)

# invalid
try:
    NewClass(request_id=-1138,class_prob=[1.5,0.8],embedding=[0.12,0.44])
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err["loc"],"-->",err["msg"])

print("-"*50)

# strict and Frozen
"""
strict=True
Stops Pydantic from auto-converting types (like "10" into 10) 
so user_id must already be a real int.
If you pass "10" instead of 10, it raises a ValidationError.

frozen=True
Locks user_id after creation so nobody can accidentally change it later.
Trying u.user_id = 20 raises a ValidationError
"""
from pydantic import BaseModel,ValidationError,Field

class StrictUser(BaseModel):
    user_id:int=Field(strict=True,frozen=True)
    val :int

u = StrictUser(user_id=10,val="10")
print(u)

#u = StrictUser(user_id="10",val="10") -->this can show error 
#print(u)

#u.user_id=12 -->this can show error

print("-"*50)
"""
#frozen class 
from pydantic import BaseModel,ValidationError,Field

class StrictUser(BaseModel,frozen=True):
    user_id:int=Field(strict=True,frozen=True)
    val :int

u = StrictUser(user_id=10,val="10")
print(u)
"""

print("-"*50)

#exclude
from pydantic import BaseModel,ValidationError,Field

class Session(BaseModel):
    user_name:str
    api_key :str =Field(exclude=True)

s = Session(user_name="Aditya",api_key="jhgfdnm")
print(s)
print(s.api_key)
print(s.model_dump())
"""
model_dump() turns your Pydantic model object (s) into 
a regular Python dictionary ({"use_name": ...}), which makes 
it easy to serialize, send in APIs, or save as JSON.

"""
