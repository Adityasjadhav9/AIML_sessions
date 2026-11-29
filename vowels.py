str1 = "asdfghjkqwertyuiopzxcvbnm"
count = 0

for i in str1:
    if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
        count += 1

print("Total vowels:", count)
