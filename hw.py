number = int(input("Enter number :"))
if number >= 1 and number <= 100:
    print("The number is in between 1 and 100")
else:
    print("The number is not in between 1 and 100")

2.
input_num = int(input("Enter number :"))
if input_num % 2 ==0:
    print("The number is even.")
else:
    print("The number is odd.")   

3.
number = int(input("Enter a number :"))
if num==1:
    print("january")
elif number==2:
    print("February")
elif number==3:
    print("March")
elif number==4:
    print("April")
elif number==5:
    print("May")
elif number==6:
    print("June")
elif number==7:
    print("July")
elif number==8:
    print("August")
elif number==9:
    print("September")
elif number==10:
    print("October")
elif number==11:
    print(November)
elif number==12:
    print(December)
4.
marks = 55
if marks>=80:
    print("grade: A")
elif marks>=60:
    print("grade: B")
elif marks>=50:
    print("grade: C")
elif marks>=45:
    print("grade: D")
elif marks>=25:
    print("grade: E")
else:
    print("grade: F")

5.
number = int(input("Enter a number:"))
if number%7==0:
    print("Number is divisible by 7")
else:
    print("Number is not divisible by 7")

6.
num1 = int(input("Enter first number: "))
Num2 = int(intput("Enter second number: "))
operator == input("enter operator")
if operator == '+':
    print(num1+num2)
elif operator == '-':
    print(num1-num2)
elif operator == '*':
    print(num1*num2)
elif operator == '/':
    print(num1/num2)
else:
    print("Invalid operator")

7.
salary = int(input("Enter your salary: "))
credit = int(input("Enter credit score: "))
if salary>= 50000 and credit>=700:
    print("Eligible")
else:
    print("Not eligible")

8.
n = int(input("Enter a number: "))
if n%3==0 and n%5==0:
    print("FizzBuzz")
elif n%5==0:
    print("Buzz")
elif n%3==0:
    print("Fizz")
else:
    print(n)

9.
character = input("enter any letter:")
if character in 'aeiou':
    print("vowel")
else:
    print("consonant")

10. 
marks= int(input("Enter marks: "))
if marks>=90:
    print("Grade: A")
elif marks>=80:
    print("Grade: B")
elif marks>= 70:
    print("Grade: C ")
else:
    print("Grade: Fail")

11.
age = int(input("Enter an age: "))
if age<13:
    print("Child")
elif age>=13 and age<=19:
    print("Teenager")
else:
    print("Adult")

12. 
char = input("enter any character: ")
if char.isupper():
    print("Uppercase")
if char.islower():
    print("Lowercase")
else:
    print("Digit")

13.
color = input("Enter color: ")
if color == 'red':
    print("Stop")
elif color == 'yellow':
    print("Get ready")
elif color == 'green':
    print("Go")
else:
    print("error")

14.
age = int(input("Enter an age: "))
exp = int(input("Enter experience: "))
if age>18 and exp>=2 :
    print("Eligible")
else:
    print("Not Eligible")

15.
temperature = int(input("Enter temperature: "))
if temperature>30:
    print("It's hot, stay hydrated!")
elif 15<= temperature <= 30:
    print("Enjoy the weather!")
else:
    print("It's cold, wear warm clothes!")

16.
items = input("Enter items: ")
if items == "pizza":
    print("$10")
elif items == "burger":
    print("$7")
else:
    print("$8")

17. 
height = float(input("Enter height: "))
if height>=6:
    print("Selected")
else:
    print("Not Selected")

18.
age= int(input("Enter age: "))
if age>=18:
    print("Allowed")
else:
    print("Not Allowed")

19. 
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "password123":
    print("Access Granted")
else:
    print("Access denied")

20.
month = int(input("Enter month number: "))
if month in {12,1,2}:
    print("Winter")
elif month in {3,4,5}:
    print("Spring")
if month in {6,7,8}:
    print("Summer")
else:
    print("Autumn")




