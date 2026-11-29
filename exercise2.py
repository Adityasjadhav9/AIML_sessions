num =33566763534
rev = 0
while(num/10!=0):
    rev = rev * 10 +(num%10)
    num = num // 10
print(rev)
