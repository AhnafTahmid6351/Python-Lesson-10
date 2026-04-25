startNo = int(input("Enter a starting number:"))
endNo = int(input("Enter a ending number:"))
print("Prime numbers between", startNo, "and", endNo,"are:")
for num in range(startNo, endNo+1):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            print(num)