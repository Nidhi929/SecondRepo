#1 
n = int(input())
for i in range(1,11):
    print( n * i, end = " ")
    

#2
s = "Geeks"
for i in range(0,len(s),2):
    print(s[i], end = "")
    
#3
x = 3
while x>=0:
    print(x, end = '')
    x -=1
    
#4
x = 10
i = 1
while i * i <= x:
    print( i * i, end ='')
    
    
#5. 
n = 4
n = n-1
while n >=0:
    print(n, end = '')
    n-=1
    
#6. 
a = 10
if a>100:
    print("Big")
else:
    print("Small")
    
    
#7. 
number = 12
if number % 3==0 and number %5 ==0:
    print("FizzBuzz")
elif number % 3==0:
    print("Fizz")
elif number % 5 ==0:
    print("Buzz")
else:
    print(number)


#8. 
n = 9
if n % 2==0:
    print("Friend")
else:
    print("You")
    
     

