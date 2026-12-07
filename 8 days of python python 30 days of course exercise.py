      # exercise add nquestion no 1
      # create a empty dicitionary called dog 

dog = {}
print(dog)
          # question no 2
          # add name,colour,breed,legs,age to the dicitionary solvedit

dog = {}

dog["name"] = "gultair"
dog["color"]= "black"
dog["legs"] = 4 
dog["breed"] = "germen shepadord"
print(dog)
         # question no 3
         # ccreate a dicitionary and add first name, last name, gender , age , martial status ,skills , country ,city , address
student = {}
student["first_name"] = "rehan"
student["last_name"] = "ali"
student["gener"] = "male"
student["age"] = 22
student["martial stautus "] = "married"
student["skills"] = "coding"
print(student)
       # question no 4
       # get the length of student dictionary
student = {
'first_name':'ali',
'last_name':'raza',
'age' : 20,
}
print(len(student))

      # question no 5
      #get the value of skills and  check data type
student = {
    'skills':['python ','math']}
print(student["skills"])
print(type(student["skills"]))
        # question no 6
        # modify the skills value adding one or two
student = {
    'skills': ["python", "math"]}
student["skills"].append("english")
student["skills"].append("aict")
print(student["skills"])
          # question no 7
          # get the dictionary as left
student = {
    'first_name': "ali",
    "last_name": "raza",
    'gender' : "male",
    "age": 22,
    "martial_status": "married",
    "skills": ["python",'math'],
    "coubtry": 'pakistan'}
print(list(student.keys()))
        # question no 8
        # get the dictionary value as left
student = {
    'first_name': "ali",
    "last_name": "raza",
    'gender' : "male",
    "age": 22,
    "martial_status": "married",
    "skills": ["python",'math'],
    "coubtry": 'pakistan'}
print(list(student.values()))


        # question no 9
        # change the dictionary list into tupple using item() method

student = {
    'first_name': "ali",
    "last_name": "raza",
    'gender' : "male",
    "age": 22,
    "martial_status": "married",
    "skills": ["python",'math'],
    "coubtry": 'pakistan'}
print(list(student.items()))
            # question no 10
            # delete one of the items in the list
student = {
    'first_name': "ali",
    "last_name": "raza",
    'gender' : "male",
    "age": 22,
    "martial_status": "married",
    "skills": ["python",'math'],
    "coubtry": 'pakistan'}
student.pop("age")
print(student)
                # question 11
                # delete one of the dictionaries
student = {
    'first_name': "ali",
    "last_name": "raza",
    'gender' : "male",
    "age": 22,
    "martial_status": "married",
    "skills": ["python",'math'],
    "coubtry": 'pakistan'}
del student

print(student)
    





























