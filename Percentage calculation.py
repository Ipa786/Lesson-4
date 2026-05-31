print("Enter marks Obatained in 4 subjects:")

math = int(input("Maths: "))
science = int(input("Science: "))
english = int(input("English: "))
arabic = int(input("Arabic: "))

sum = math + science + english + arabic
print("The sum of math, science, english and arabic is:", sum)

percentage = (sum / 400) * 100
print(end="Percentage Mark = ")
print(percentage, "%")