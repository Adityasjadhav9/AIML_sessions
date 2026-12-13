#Q11
"""
str = 'name'
print(str)
print(type(str))
#Q12
def add(a: int,b:int)-> int:
    return a + b
print(add(10,10))
#Q13
def greet(x:str)-> str:
    return "Hello " + x
print(greet('ad'))
#Q14
def fun1(x:list[int])-> int:
    return sum(x)
print(fun1([1,2,3]))
#Q15
def accept_tuple(x:tuple[int,int,int])->tuple[int,int,int]:
    return x
print(accept_tuple((1,2,3)))
#Q16
def accept_setof_str(x:set[str])->int:
    return len(x)
print(accept_setof_str(['ad','sh','ja']))
#Q17
def dict(prices: dict[str,int])->None:
    for name, price in prices.items():
        print(name,"-->",price)
dict({
    "chair":500,
    "table":1000,
    "bed":2000
})
#18

def process_id(item: int / str) -> None:
    print("ID:", item)
    print("Type:", type(item))

process_id(100)
process_id("ADI101")
"""
#19
def accept_opton(name: str | None = None) -> None:
    if name is not None:
        print( "hello duest:" + name)
    else:
        print('hello unknown')
accept_opton("aditya")
accept_opton()
#20
def accepting_list(x: list[str])-> None:
    for item in x:
        print(item)
accepting_list(['ad','as'])
#21
from collections.abc import Iterable
def reverse_items(items: Iterable[int])->list[int]:
    return list(items)[::-1]
print(reverse_items([1,2,3]))
print(reverse_items((1,2,3)))
#Q22
from typing import Any
def print_any(x:Any):
    return x
print(print_any('adi'))
print(type(print_any('adi')))
print(print_any(1))
print(type(print_any(1)))
#Q23
def asclong(x:list[str])->str:
    return max(x,key=len)
print(asclong(['as','gfd','hgfd']))
#24
def accept_dec(prices: dict[str,int])->int:
    return sum(prices.values())
print(accept_dec({
    "phone:":100000,
    "laptop:":70000
}))
#25
def asc_lns(x:list[int])->list[int]:
    result: list[int]=[]
    for i in x:
        if i%2 ==0:
            result.append(i)
    return result
print(asc_lns([1,2,3,4,5,6,7,8]))

#26
class Student:
    def __init__(self ,name:str, age:int, marks:float) ->None:
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("name:",self.name)
        print("age:",self.age)
        print("marks",self.marks)

s1 = Student("Aditya",23,99.9)
s1.display()

#27
class Student:
    def __init__(self, name: str) -> None:
        self.name = name

def get_student_name(student: Student) -> str:
    return student.name

s1 = Student("Aditya")
print(get_student_name(s1))

#28
def accept(x:list[int] | tuple[int, ...])->int:
    return max(x)

print(accept([1,2,3]))
print(accept((4,5,6)))

#29
def employee_details(employee: dict[str, str | int]) -> None:

    for key, value in employee.items():
        print(key, "-->", value)


employee_details({
    "Name": "Aditya",
    "Age": 22,
    "Employee_ID": 101,
    "Department": "IT"
})

#30

def find_largest(numbers: list[int]) -> int | None:

    if len(numbers) == 0:
        return None

    return max(numbers)


print(find_largest([10, 50, 30, 90]))
print(find_largest([]))

#31
int = '11'
print(int)
print(type(int))
#32
def multiply(x: int, y:int)-> int:
    return x*y
print(multiply(5,6))
#33
def welcome(name: str)->str:
    return "welcome "+name
print(welcome('aditya'))
#34
def accli(x:list[int])->int:
    return min(x)
print(accli([10,2,3,4]))
#35
def acctup(x:tuple[str,str])->tuple[str,str]:
    return x
print(acctup(("Aditya","jadhav")))
#36
def accset(x:set[int])->int:
    return len(x)
print(accset({1,2,3,4,6}))
#37
def destu(x:dict[str,int])->None:
    for name,marks in x.items():
        print(name,"-->",marks)
destu({
    "aditya":100,
    "bkj":99,
    "vish":100
})
"""
#38
def product_price(price: float | int) -> None:
    print("price:",price)
    print("type:",type(price))
product_price(10)
"""
#39
def asc_optional_city(x: str | None = None)->None:
    if x is not None:
        print("optional city: ",x)
    else:
        print("City is not provided")
    
asc_optional_city("karad") 
asc_optional_city()   
#40
def acclis(numbers:list[int])->None:
    for num in numbers:
        print(num)
acclis([1,2,3,4,4,5])
#41
from collections.abc import Iterable

def acciter(x: Iterable[str])->list[str]:
    return list(x)
print(acciter(('adi','shivaji','jadhav')))
print(acciter(['adi','shivaji','jadhav']))
print(acciter({'adi','shivaji','jadhav'}))

#42
from typing import Any
def accany (x: Any)->Any:
    return x
print(accany({1,2,3}))
print(accany((1,2,3)))
print(accany([1,2,3]))
print(accany(['Aditya']))
print(accany((100)))

#43
def acclist(xx:list[str])->int:
    total: int = 0
    for x in xx:
        total = total + len(x)
    return total
print(acclist(['aditya','aditfnkffh']))

#44
def accdicti(marks:dict[str,int])->float:
    total: int = sum(marks.values())
    average: float = total / len(marks)
    return average

print(accdicti({
    "aditya":80,
    "vishal":90,
    "sangram":70
}))

#45
def grater(numbers: list[int])-> list[int]:
    result: list[int]=[]
    for num in numbers:
        if num > 10:
            result.append(num)
    return result

print(grater([10,11,12,23,5,5,55,77,44,2,6]))

#46
class emp:
    def __init__(self,name:str,age:int,salary:float)->None:
        self.name = name
        self.age = age
        self.salary = salary
    def display(self)->None:
        print("employee name: ",self.name)
        print("employee age: ",self.age)
        print("employee salary: ",self.salary)
e1 = emp("kunal",23,40000.40)
e1.display()

#47
class Empl:

    def __init__(self,name:str,salary:float)->None:

        self.name = name
        self.salary = salary

def emplobj(empl:Empl)->float:
    return empl.salary 

e2 = Empl("ad",45678.0)
print(emplobj(e2))

#48
def ac(x:list[str]|tuple[str,...])->str:
    return x[0]
print(ac(['pyjhr','dffg','gfd']))
print(ac(('pyjhr','dffg','gfd')))
"""
#49
def student_details(student: dict[str, str | int]) -> None:

    for key, value in student.items():

        print(key, "-->", value)


student_details({
    "Name": "Aditya",
    "Age": 22,
    "Roll_No": 101,
    "College": "SIT"
})
"""
#50
def find_smallest(numbers: list[int]) -> int | None:

    if len(numbers) == 0:
        return None

    return min(numbers)
print(find_smallest([10, 20, 5, 40, 2]))
print(find_smallest([]))

#51
def bvc(numbers:list[int])->list[int]:

    result: list[int] =[]

    for num in numbers:
        if num < 20:
            result.append(num)
    return result

print(bvc([3,4,5,2]))

#52
def alt(x:list[int] | tuple[int, ...])->int:
    return x[-1]
print(alt([1,2,3,4]))
print(alt([7,4,73,6]))


#53 
from typing import Literal

def set_status(website: str,status: Literal["active", "inactive", "maintenance"])->str:
    return f"{website} name has status {status}"

print(set_status("Google", "active"))
print(set_status("Facebook", "inactive"))
print(set_status("Amazon", "maintenance"))

#54

from typing import Literal

def payment_method(name: str,payment: Literal["cash", "upi", "card"])->str:
    return f"{name} selected {payment} payment"

print(payment_method("Aditya", "upi"))
print(payment_method("Rahul", "cash"))
print(payment_method("Ram", "card"))

#55
from enum import Enum

class Department(Enum):
    IT = "information Technology"
    HR = "Human Resources"
    SALES = "sales"
def assign_department(employee: str,department: Department)->str:
    return f"{employee} belongs to {department.name},department.value ={department.value}"

print(assign_department("Aditya", Department.IT))
print(assign_department("Rahul", Department.HR))
print(assign_department("Ram", Department.SALES))

#56

from enum import Enum

class OrderStatus(Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"

def check_order(order_id: int,status: OrderStatus)->str:
    return f"order {order_id:} has status name {status.name} and value {status.value}"
print(check_order(101, OrderStatus.PENDING))
print(check_order(102, OrderStatus.SHIPPED))
print(check_order(103, OrderStatus.DELIVERED))



