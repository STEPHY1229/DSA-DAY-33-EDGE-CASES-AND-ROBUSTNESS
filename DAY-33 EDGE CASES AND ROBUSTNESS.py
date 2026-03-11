# EDGE CASES AND ROBUSTNESS

# write a code to print the MAX ELEMENT in a ARRAY.
# write a code to print the different Cases in a Array.
# write a code to perform STRING EDGE CASES.
# write a code to perform PALINDROME EDGE CASES.


# write a code to print the MAX ELEMENT in a ARRAY.
'''arr=list(map(int,input("Enter Elements:").split()))
if len(arr)==0:
    print("Array is empty.")
else:
    print("Max Element is:",max(arr))'''
    
# write a code to print the different Cases in a Array.
'''arr=list(map(int,input("Enter Elements:").split()))
if len(arr)<=1:
    print("Result:",arr)
elif len(arr)>1:
    print(max(arr))
else:
    slow=0
    for fast in range(1,len(arr)):
        if arr[slow]!=arr[fast]:
            slow+=1
            arr[slow]=arr[fast]
    print("Result:",arr[:slow+1])'''
    
    
# write a code to perform STRING EDGE CASES.
'''s=input("Enter a string:")
if s=="":
    print("String is empty.")
else:
    print("String:",s)
    print("Length of String",s,"is:",len(s))'''
    

# write a code to perform PALINDROME EDGE CASES.
s=input("Enter a string:").lower()
if len(s)<=1:
    print(s,"Palindrome")
elif s==s[::-1]:
    print(s,"Palindrome")
else:
    print(s,"Not a Palindrome") 