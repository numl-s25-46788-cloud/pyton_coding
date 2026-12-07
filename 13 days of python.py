       # question no 1  exercsise 13 days of coding
       # filter only negtaive and zero inthe list using list comprhensive     
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

result = [x for x in numbers if x <= 0]

print(result)
                 # question no 2
                 # flattlen in the list into one dimensional list

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

result = [x for row in list_of_lists for x in row]

print(result)
             # question no 3
             # create the  given list of tuple using list comprehensive

result = [(i, 1, i, i**2, i**3, i**4, i**5) for i in range(11)]

print(result)
             # question no 4
             #  convert countries list into new list

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

result = [[c[0].upper(), c[0][:3].upper(), c[1].upper()] for row in countries for c in row]

print(result)
                 # question no 5
                 # change countries list to  a list of dictionaries



countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

result = [{'country': c[0].upper(), 'city': c[1].upper()} for row in countries for c in row]

print(result)
                   # question no 6
                   # change name  list to concatenedd strings
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]

result = [name[0] + " " + name[1] for row in names for name in row]

print(result)
                    # question no 7
                    # write a lambda function to calculate slope oor y intecepted of a linear function
# Slope formula
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)

# Y-intercept formula
intercept = lambda x, y, m: y - m * x

print(slope(1, 2, 3, 6))
print(intercept(1, 2, 2))





























                
