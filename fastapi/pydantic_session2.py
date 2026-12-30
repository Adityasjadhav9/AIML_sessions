print("-"*50)

from pydantic import BaseModel,ValidationError
class Product(BaseModel):
    product_id:int
    name: str='Aditya'
 
#optional and non-nullable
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

#optional and non-nullable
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

from pydantic import BaseModel,ValidationError
class Product(BaseModel):
    product_id:int
    name: str | None = None
 
#optional and nullable
#What happens when value is not passed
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

from pydantic import BaseModel,ValidationError
class Product(BaseModel):
    product_id:int
    name: str | None = None
 
#optional and nullable
#What happens when value is None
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

class Product(BaseModel):
    product_id: int = "abc"

p = Product()
print(p)

# Note-this does not shows error because
# pydantic does not validate default values by itself
# because of pydantic needs faster execution thats why 

print("-"*50)

from datetime import datetime, UTC
import time
class BadExample(BaseModel):
    created_dt: datetime = datetime.now(UTC)

b1 = BadExample()
time.sleep(2)
b2 = BadExample()

print(b1)
print(b2)

print("-"*20)

#correct example

from uuid import UUID,uuid4
from pydantic import BaseModel,Field
import time

class GoodExample(BaseModel):
     request_id:UUID = Field(default_factory=uuid4)
     created_at: datetime = Field(default_factory = lambda: datetime.now(UTC))

g1 = GoodExample()
time.sleep(2)
g2 = GoodExample()

print(g1)
print(g2)

print(g1.created_at == g2.created_at) # always false

print("-"*50)

class LLMChatRequest(BaseModel):
     #required
    prompt:str

    #optional with sensible production defaults
    model:str = "gpt-40-mini"
    temperature: float = 0.7
    max_tokens: int | None = None #None = let provider use model default
    system_prompt: str|None = None #optional system instruction
    stop_sequences: list[str]=Field(default_factory=list)

    # Auto_generated metadata per request
    trace_id: UUID = Field(default_factory= uuid4)
    created_at : datetime = Field(default_factory=lambda:datetime.now(UTC))

req = LLMChatRequest(prompt="Explain RAG in 2 sentences.")
print(req)

req.stop_sequences.append("hello stop")

print(req)

print("-"*50)
print("-"*50)
print("-"*50)

class Prompt(BaseModel):
    text: str = Field(description="user text value")
    user_id: str = Field(...,description= "Caller user id")
    value: str | None = Field(default=None,description="randome value")

print(Prompt(text="abc",user_id="pqr",value=None))

print("-"*50)

# how to validate default values 
class ValidateVal(BaseModel):
    product_id : int = Field(default="xyz",validate_default=True)

try:
    ValidateVal()
except ValidationError as e:
     print(e.errors()[0]['msg'])

# Dynamic data assign 
class ModelData(BaseModel):
    model_name: str
    version: int = 1
    attribute_val: str = Field(
         default_factory=lambda data:f"{data['model_name']}:{data['version']}"
    )

a = ModelData(model_name="gpt")
print(a)

print("-" * 50)
print("-" * 50)
print("Practice Question ans ")

#Question for practice

"""
create an ExperimentRun(BaseModel) fro an ML training tracker with:

experiment_name: str(required,non-nullable)
parent_run_id:str|None(required key,can be None)
learning_rate: float = 0.001(optional,non-nullable)
run_id:UUID(auto-generated fresh UUID per instance via Default_factory)
metrics: dict[str,float](default to fresh empty dict{}via default_factory)

test creating 2 separate runs and verify run1.run_id != run2.run_id!
"""
from uuid import UUID, uuid4
from pydantic import BaseModel
class ExperimentRun(BaseModel):  
    experiment_name:str
    parent_run_id:str|None = None
    learning_rate:float = 0.001
    run_id:UUID=Field(default_factory=uuid4)
    matrics:dict[str,float] = Field(default_factory=dict)

run1 = ExperimentRun(experiment_name="fast run",matrics={
    'distance':5.59,
    'time':5.5
})
run2 = ExperimentRun(experiment_name="slow run")

print(run1)
print(run2)

print (run1.run_id != run2.run_id)

