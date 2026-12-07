def sum(x,y):
    sum = x+y
    return sum
print(sum(4,6))
         #  question no 2
        
def area(radious):
    if radious < 0:
        return "radious cannot be negative"
        formula = pi*r^2
        return formula
print(area(4))
              #question no 3 exercise 1
     #""" take aribatary number of arguments and sum all the arguments"""
def add_all_nums(*args):
    total = 0
    for num in args:
        if isinstance(num,(int,float)):
            total = total + num
        else:
            return "all arguments  must be number"
    return total
print(add_all_nums(10,20,30))
print(add_all_nums(5,8,7))
                  #QUESTION NO 4 EXEERCISE 1
                    # WRTE A FUNCTION THAT ELSISU CONVERT TO FARHENHAI

def convert_celsius_to_farheniate(celsius):
    formula = (celsius * 9/5)+ 32
    return formula
print(convert_celsius_to_farheniate(25))
                   # QUESTION NO 5 EXERCISE 1
                   # write a function check season on the base of month
def check_season(month):
    month = month.lower()
    if month in ["sep", "oct" , "nov"]:
        return "autumn"
    elif month in ["dec", "jan", "feb",]:
        return "winter"
    
    elif month in ["march", "apr", "may"]:
        return "spring"
    elif month in p[june , july , august]:
        return "summer"
    else:
        "invlid month"
print(check_season("may"))



    #QUESTION NUMBER 6 EXERCISE

        # Write a function called a slope which return a slope of a linear line


def slope(x1, x2, y1, y2):
    formula = (y2-y1)/(x2-x1)
    return formula
print(slope(2,4,6,8))


        #question no 7 exercise 11
     #write a function which clculte solution a quadratic formula
def solve_quadratic_eq(a,b,c):
    d =  b*b - 4*a*c
    x1 = (-b + d**1/2) / 2*a
    x2 = (-b - d**1/2) / 2*a
    return x1, x2
print(solve_quadratic_eq(2,3,6))


       # question no 8
       #declare a function named print_list it take list as perimeter and it print each element of the list
def print_list(my_list):
    for item in my_list:
        print(item)
print_list(["apple","banana","mango"])

        #question no 9
       # write a function that print a number as reverse
def reverse_list(my_list):
    new_list = []
    i = len(my_list)-1
    while i>= 0:
        new_list.append(my_list)
        i= i-1
        return new_list
    print(reverse_list([1,2,8,5,3]))
    print(reverse_list(["apple", "mango","banana"]))

     # question no 10
     #write a function that given name capitalize_list_item and capital charcter
def capitalize_list_item(my_list):
    new_list = []
    for item in my_list:
        new_list.append(item.upper())
        return new_list
print(capitalize_list_item(["mango"]))

        #question no 11item
        # write a function that give named add_item to create add new 
def add_item(my_list,item):
    new_list = my_list.copy()
    if item in new_list:
        new_list.add(item)
        return new_list
food_stuff = ["potato","tomato"];
print(add_item(food_stuff,"meat"))


          #question no 12
           # define a functiuon that given a name remove_list and remove item for a list
def remove_item(list,item):
    list.remove(item)
    return list
        
        
number = [1,2,3,4,5]
print(remove_item(number,3))
        #question no 13
         # define a function that give name sum_of_number it take a number perimeter and its add all the number in range
        
def sum_of_number(n):
    total = 0
    for i in range(1,n+1):
        total = total + i
    return total
print(sum_of_number(5))
print(sum_of_number(10))
print(sum_of_number(100))
            #question no 14
            #define a function named sum_of_odd .  it take a number operation and it add all the odd number
def sum_of_odd(n):
    total = 0
    for i in range(1,n+1):
        if i % 2 != 0:
            total = total + i
    return total
print(sum_of_odd(5))
print(sum_of_odd(10))
print(sum_of_odd(20))

              # exercise no 2 question 1
              # dfine a function that given named even-or_odd. it take a postive integer and it count even or iodd number
def even_and_odd(n):
    even = 0
    odd = 0
    for i in range(n+1):
        if i%2 == 0:
            even = even+1
        else:
            odd = odd+1
print(even_and_odd(100))
                  #question no 2
                # define a function that given named is_empty it take as perimeter check its empoty or not
def empty(value):
    if value == "":
        return True
    else:
        return False
print(empty("hello"))
print(empty(""))
           # question no 3
           # define a fumnction find mean,medium mode range varinace standarad deviation
# caluate mode
def calculate_mean(numbers):
    return sum(numbers) / len(numbers)


def calculate_median(numbers):
    numbers.sort()
    n = len(numbers)

    if n % 2 == 1:
        return numbers[n // 2]
    else:
        return (numbers[n // 2 - 1] + numbers[n // 2]) / 2


def calculate_mode(numbers):
    return max(numbers, key=numbers.count)


def calculate_range(numbers):
    return max(numbers) - min(numbers)


def calculate_variance(numbers):
    mean = calculate_mean(numbers)
    return sum((x - mean) ** 2 for x in numbers) / len(numbers)


def calculate_std(numbers):
    import math
    return math.sqrt(calculate_variance(numbers))


numbers = [2, 4, 6, 8, 4]

print("Mean:", calculate_mean(numbers))
print("Median:", calculate_median(numbers))
print("Mode:", calculate_mode(numbers))
print("Range:", calculate_range(numbers))
print("Variance:", calculate_variance(numbers))
print("Standard Deviation:", calculate_std(numbers))

          # question no 4
          # write a function called greet solution
def greet(name="Guest"):
    print("Hello, " + name + "!")

greet()
greet("Alice")

              # exe 3 question no 1
              # write a function which check if number is prime
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

print(is_prime(7))
print(is_prime(10))

                # questionno 2
                # write a function check all the number is unique

def unique_items(lst):
    if len(lst) == len(set(lst)):
        return True
    else:
        return False

print(unique_items([1, 2, 3, 4]))
print(unique_items([1, 2, 2, 3]))

                  # question no 3
                  # write a function which check if all items of the item of the list are the same data type
def same_data_type(lst):
    for item in lst:
        if type(item) != type(lst[0]):
            return False

    return True

print(same_data_type([1, 2, 3, 4]))
print(same_data_type([1, "hello", 3]))
                           # question no 4
                           # write a function which check if provided variable is a valid pythonm variable import keyword

def is_valid_variable(name):
    if name.isidentifier() and not keyword.iskeyword(name):
        return True
    else:
        return False

print(is_valid_variable("my_name"))
print(is_valid_variable("123abc"))
print(is_valid_variable("for"))
print(is_valid_variable("age"))
                  # question no 5
                  # create a function called most spoken language . it should return 10 or 20 mopst spoiken
from countries_data import countries

def most_spoken_languages(n=10):
    languages = {}

    for country in countries:
        for language in country["languages"]:
            if language in languages:
                languages[language] += 1
            else:
                languages[language] = 1

    result = sorted(languages.items(),
                    key=lambda x: x[1],
                    reverse=True)

    return result[:n]

print(most_spoken_languages(10))














V










































        







    
