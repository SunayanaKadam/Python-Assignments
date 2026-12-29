# Write a lambda function which accepts three number and returns largest number

#def LargestNumber(No1,No2,No3):
#       if No1 > No2 and No1 > No3:
#        return No1
#       elif No2 > No1 and No2 > No3:
#          return No2
#       else:
#        return No3 

LargestNumber = lambda No1, No2, No3: No1 if No1 > No2 and No1 > No3 else No2 if No2 > No1 and No2 > No3 else No3

def main():
   No1 = int(input("Enter first number: "))
   No2 = int(input("Enter second number: "))
   No3 = int(input("Enter third number: "))

   Ans = LargestNumber(No1,No2,No3)

   print("Largest Number is: ",Ans)

if __name__ == "__main__":
   main()

