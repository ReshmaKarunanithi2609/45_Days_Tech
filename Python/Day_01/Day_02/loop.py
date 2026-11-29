#write a program to compute the sum of the sum of the first 5 natural numbers


sum=0
for i in range(1,6):
    sum=sum+i
print("sum of five natural numbers:",sum)

#write a program to read 10 numbers from the keyboard and find their sum and average

print("=================sum and average of 10 numbers problem================")
a=[]
print("enter the 5 numbers")
for i in range(5):
    num=int(input("Enter num "+ str(1+i)))
    a.append(num)
print(a)
sum=0
for i in a:
    sum=sum+i
    avg=sum/len(a)
print("sum of the a:",sum)
print("avg of the a:",avg)

#cube number

print("cube number")
for i in range(1,6):
  print("number is ",i,"and the cube of the ",i,"is:",i**3)

#cube number

n = int (input("Enter number of tearm:"))
for i in range(1,n+1):
  print("number is ",i,"and the cube of the ",i**3)


 
    
    

      
      

      
