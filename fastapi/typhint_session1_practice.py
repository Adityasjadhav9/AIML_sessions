#Q11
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

