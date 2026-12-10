print("BMI calculator")
Name = input("Enter your Name: ")
Age = input("Enter your Age: ")
Height = float(input("Enter your Height in meters: "))
Weight = float(input("Enter your Weight in kg: "))

# BMI formula: Weight divided by (Height squared)
BMI = Weight / (Height ** 2)

print("\nHealth Report Card")
print(f"Name: {Name}")
print(f"Age: {Age}")
print(f"Height: {Height} m")
print(f"Weight: {Weight} kg")
# Rounded to 2 decimal places for better readability
print(f"BMI: {round(BMI, 2)}") 

# Conditional logic based on standard adult BMI categories
if BMI < 18.5:
    print("Status: Underweight")
elif 18.5 <= BMI < 25.0:
    print("Status: Healthy / Normal Weight")
elif 25.0 <= BMI < 30.0:
    print("Status: Overweight")
else:
    print("Status: Obesity")
