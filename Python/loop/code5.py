numbers=(1,2,4,8,16,32,64,128,256,512)
x=int(input("enter any number to search:"))
i=0
found=False
while i<len(numbers):
    if numbers[i]==x:
        found=True
        
        break

    i+=1

if found:
    print("number found")
else:
    print("number not found")