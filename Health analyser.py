print("===== HEALTH ANALYZER =====")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

bmi = weight / (height * height)

if bmi < 18.5:
    category = "Underweight"
    recommendation = "Eat more nutritious food."
elif bmi < 25:
    category = "Normal Weight"
    recommendation = "Keep maintaining your health."
elif bmi < 30:
    category = "Overweight"
    recommendation = "Exercise regularly."
else:
    category = "Obese"
    recommendation = "Consult a doctor."

print("\n===== RESULT =====")
print("Name:", name)
print("Age:", age)
print("BMI:", round(bmi, 2))
print("Category:", category)
print("Advice:", recommendation)
