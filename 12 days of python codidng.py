             # question no 1   exercise 1
             # write a function generate  six digit / charcter  random user id
import random
import string

def random_user_id():
    character =string.ascii_lowercase + string.digits

    user_id = ''.join(random.choices(character, k=6))

    return user_id
print(random_user_id())
           # question no 2 exe 1
           # modify the previous task  declare a function named  user name id gen by user it doesnot take perimter but it take two perimeter two using input  one is the input is the character
import random
import string
def user_id_gen_by_user():
               characters = string.ascii_letters + string.digits
               length = int(input("enter the number of charcter: "))
               count = int(input("enter number of ids: "))
               for i in range(count):
                   user_id = ''.join(random.choice(characters, k = length))
                   print(user_id_gen_by_user())


        # question no 3 exercise 1
        # write a function named rgb_colour_gen . it will genertae rgb colour 3 valuse ranging from 0 to 255 each
import random
def rgb_color_gen():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f'rgb({r},"g","b")'
print(rgb_color_gen())
           # question no 1 exercise 2
             # write a function  list_of_hexa_color which return any number of hexadeciamal color in an array

import random
def list_of_hexa_colors():
    colors = []
    characters = "0123456789abcdef"
    for i in range(3):
        color = '#'
        for j in range(6):
            color += random.choice(characters)
            colors.append(color)
            return color
print(list_of_hexa_colors())
        #questio 2
          # write a function  which return any numberof rgb color in an array
import random
def list_of_rgb_colors():
    colors = []
    for i in range(3):
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        color = f'rgb({r},{g},{b})'
        colors.append(colors)
        return colors
print(list_of_rgb_colors())
          # question no 3 exe 2
          # write a function genertare  colour which can genertade any number of hexa or rgb color

import random

def generate_colors(type, number):
    colors = []

    for i in range(number):
        if type == 'hexa':
            color = '#'
            for j in range(6):
                color = color + random.choice('0123456789abcdef')
            colors.append(color)

        elif type == 'rgb':
            color = 'rgb(' + str(random.randint(0,255)) + ',' + str(random.randint(0,255)) + ',' + str(random.randint(0,255)) + ')'
            colors.append(color)

    return colors

print(generate_colors('hexa', 3))
print(generate_colors('rgb', 3))
              # questio n0 1 exer cise
              # call your function shuttle list it take a list as a perimetr and it return a shuffled list
import random

def shuffle_list(my_list):
    random.shuffle(my_list)
    return my_list

print(shuffle_list([1, 2, 3, 4, 5]))
            # question no 2 exercse 3
            # write a function whiich retrun an array of seven random number in random number in a range of 0to 9  all the number m ustb baeunique
import random

def unique_numbers():
    numbers = random.sample(range(10), 7)
    return numbers

print(unique_numbers())
























































































    
