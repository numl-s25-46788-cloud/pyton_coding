      # question no 1 exe 1
      # get user using input if user is 18 year old enough to drive if below 18 give feedback wait for the missing amount of year


age = int(input("enter youyr age :"))
if age >= 18:
    print("you are old enough to drive ")
else:
    year = 18 - age
    print("you need",year,"more year learn to drive")
             # questionno 2 exe 1
             # compare the valuse of my age and your age using if else  who is older me and you use input
my_age =  22
your_age = int(input("enter your age :"))
if my_age > your_age:
    difference = my_age - your_age
    if difference == 1:
        print("i m 1 yesr older than you")
    else:
            print("i m",difference,"year older than you")
elif your_age > my_age:
        difference = your_age - my-age
        if difference == 1:
            print("i m 1 year older than you")
        else:
            print("you are",difference,"year older than you ")
else:
     print("we are the same age ")


                 #question 3 exercise
                        # get two number from the user using input promopt. if a is greater than b reruran a if a is a less then bresturn
a = int(input("enter number one "))
b = int(input("enter second number"))
if a > b:
            print(a, "is greater than",b)
elif a < b:
            print(a,"is smaller than",b)
else:
     (a,"is equal to ",b)


     # exe 2 question no 1
      # write a code which give a grade to student according to thier marks


marks = int(input("enter your martks:"))
if  marks < 50:
    print("grade f")
elif 50<marks<60:
    print("grade d")
elif 60<marks<70:
        print("gradae c")
elif 70<marks<80:
    print("grade b")
elif marks < 80:
    print("grade a")
else:
    print("invalid marks")

      #question no 2 
       # get the month from the input then check the season is what using if elif condition

month = input("enter your month:")
if month == "september" or month == "october" or month == "november":
    print("autmun")
elif month == "december" or month == "january" or month == "february":
    print("spring")
elif month == "march" or month == "april" or month == "may":
    print("spring")
elif month == "june" or month == "july" or month == "august":
    print("summer")
else:
    print("invalid month")
       #question no 3   exercise 2
       # the following list contain some fruit banan mango orange if a fruit doesnot exsist in the list and the printed modified list.
fruits = ["banana","orange", "mango", "lemon"]
new_fruits = input("enter the fruit:")
if new_fruit in fruits:
    print("that fruit already exsist in the list ")
else:
    fruits.append(new_fruit)
    print(fruits)
           # questio no 1    exe 3
           # here we have to person dictionary  feel to free to modify it .

person = {
    "frist name": "rehan ",
    "last_name": "ali",
    "age": 22,
    "country": "pakistan",
    "is_mrried": "yes",
    "skills": ["python,math,english"],
    "adress": "jhangi syedan"}
# question 1
if "skills" in person:
    print(person["skills"][2])
# question no2
if "skills" in person:
    print("python" in person["skills"])
    













    












    











     
        
