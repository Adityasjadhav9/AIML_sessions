num = 121
tem = num
rev =0
while num / 10!=0:
    rev = rev * 10 +(num%10)
    num =num // 10
if tem == rev:
    print("palleendrome")
else:
    print("not pallendrome")