print("Enter marks Obtained in 4 subjects:")
math = int(input("maths:"))
english = int(input("english:"))
science = int(input("science:"))
tamil = int(input("tamil:"))
sum = math+english+science+tamil
print("sum of math,science,english and tamil =",sum)
perc = (sum/400)*100
print(end="Pecentage Mark = ")
print(perc)