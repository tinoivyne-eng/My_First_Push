# height=float(input("Enter your weight in kg : "))
# weight=float(input("Enter your height in m: "))

# bmi=weight/ (height**2)


# print(f"BMI ={bmi}")



# a=75;100
# b=60;75
# c=50;60
# d=35;49
# e=20;35
# u=0;19

height=float(input("Enter your height in meters : "))
weight=float(input("Enter your weight in kgs : "))
bmi = weight / (height ** 2)

print(f"BMI ={bmi}")

if bmi >= 30:
    print("Obese")
elif bmi >= 25:
    print("Overweight")
elif bmi >= 18.5:
    print("Normal")
else:
    print("Underweight")


# BMI Calculator

height=float(input("Enter your height in meters : "))
weight=float(input("Enter your weight in kgs : "))
bmi = weight / (height ** 2)

print(f"BMI ={bmi}")

# Range

if bmi >= 30:
    print("Obese")
elif bmi >= 25:
    print("Overweight")
elif bmi >= 18.5:
    print("Normal")
elif bmi <18.5 and bmi >= 0: 
    print("Underweight")
else:
    print("Error: BMI must be greater than 0")

# BMI Calculator

height=float(input("Enter your height in meters : "))
weight=float(input("Enter your weight in kgs : "))
bmi = weight / (height ** 2)

print(f"BMI ={bmi}")

# Range

if bmi >= 30:
    print("Obese")
elif bmi >= 25:
    print("Overweight")
elif bmi >= 18.5:
    print("Normal")
elif bmi <18.5 and bmi >= 0: 
    print("Underweight")
else:
    print("Error: BMI must be greater than 0")

