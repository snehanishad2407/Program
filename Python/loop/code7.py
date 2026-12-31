list=[1,4,9,16,25,36,49,64,81,100]
for el in list:
    print(el) 


x=int(input("Enter any number to search:"))    
idx=0
found=False
for el in list:
    if el==x:
            print("Element found at index:",idx)
            found=True
        
idx +=1


if found==False:
        print("Element not found")