#str = "adi"
#print(type(str))
a= 1

print(type(a))

a = '1'
print(type(a))

print("-"*20)

text: str = "adi"
text1: str = "1"

print(type(text))
print(type(text1))

text2: str = 100
print(type(text2))

def fun(par):
    par.reverse()
    return par
print(fun([1,2,3]))

#using typeint
def fun1(par:list[str])-> list[str]:
    par.reverse()
    return par
print(fun(['1','2']))

def full_name (first_name,last_name):
    return first_name.title() + " " + last_name
print(full_name("Aditya","jadhav"))
#.title()--> it can convert the word in camelcase(it makes first leter capitel)

#using typeint
def full_name1(first_name: str, last_name: str):
    return first_name.title() + " " + last_name
print(full_name("aditya","patil"))

print("-"*20)

"""
Types in Type Hint
1.str
2.int
3.bool
4.bytes
5.float
"""
def get_items(item_a:str,item_b:int,item_c:bool,item_d:bytes,item_e:float):
    return item_a,item_b,item_c,item_d,item_e
print(get_items('Aditya',100,True,b"a",100.1))

print("-"*20)

from typing import Any

def random_fun(data: Any):
    return data
print(random_fun("aditya"))
print(random_fun(100))

print("-"*20)

"""
generic type
1.list[str]
2.tuple[int,int,int]
3.set[bytes]
4.dict[str,str]

"""
def process_list(items:list[str])->None:
    for item in items:
        print(item)

process_list(['1','2','3'])

print("-"*10)

def process_tuple_and_set(item_t:[int,int,str],item_s:[bytes]):
    return item_t,item_s
print(process_tuple_and_set((1,2,'A'),{b'a'}))

print("-"*10)

def product_detail_dectionary(prices:dict[str,int]):
    for item_name, item_price in prices.items():
        print(item_name,"-->",item_price)

product_detail_dectionary({"chair":500,"table":1000})

print("-"*20)
#union
#in unian we can declare variables asscepting multiple types using type seperator
#pipe sepreator(|)
def process_id(item:str | int):#this pipe seperator (|) defines union 
    print("ID: ",item, "of type: ",type(item))
process_id(100)
process_id("aditya")


#none
# it helps us to pass optional data type
def bwt_hi(name: str|None = None):
    if name is not None:
        print("hello",name)
    else:
        print("hello BWT student.....!")
bwt_hi("ram")
bwt_hi()

print("-"*20)

# usage of iterable
from collections.abc import Iterable
def reverse_array(items: Iterable[str]):
    return list(items)[::-1]
print(reverse_array(['1','2']))

print("-"*20)

"""
using typint with class

"""

class Person:
    def __init__(self,name):
        self.name = name

def get_person_name(one_person)->str:
    return one_person.name
p = Person('ram')
print(get_person_name(p))

 "/c/Users/Aditya Jadhav/OneDrive/Documents/Desktop/python_AIML"