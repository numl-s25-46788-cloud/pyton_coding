    # EXERCISE NO 1 QUESTION NO 1   python 10 days of coding
    #iterate 0 to 10 using a loop do the same using while loop
for i in range(11):
       print(i)

    # exercise no 1question 2
    # iterate 10 to 0 using for loop do the same using while loop
for i in range(10,-1,-1):
    print(i)
    # question no no 3
    # write a loop that makes seven call to print so we get on the output of thge foolowing trinagler
for i in range(1,8):
    print("#" * i)

     # question 4
     # using nested loop to create the following
for i in range(8):
    for j in range(8):
        print("#", end="")
    print()
     # question no 5
     # print a table uxing loop condition

for i in range(1,11):
    for j in range(7,8):
        print(j,"*",i,"=",j*i)


        # question no 6
        #used for loop to iterate 0 to 100 and print only even numerber
for i in range(0,101):
    if i%2 == 0:
        print(i)


         # question 8
         # used for loop to iterate 0 to 100 and print only odd number
for i in range(0,101):
    if i%2 !=0:
        print(i)
         # question no 7
         #iterate through the list ["python",numpay,panads,django,flask]
language = ["python","numpay","pandas","flask","django"]
for item in language:
    print(item)


    # exercise no 2 question no 1
total = 0
for i in range(0,101):
    total = total+i
print("sum =",total)
    # question no 3
    # used for loop to iterate 0 to 100 and print the sum of all even and all the sums
even_sum = 0
odd_sum = 0
for i in range(0,101):
     if i % 2 == 0:
         even_sum = even_sum+i
     else:
         odd_sum = odd_sum + i
print("sum of even_number",even_sum)
print("summ of odd_sum",odd_sum)




























    
