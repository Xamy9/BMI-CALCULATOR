#create a   Bmi function given the value weight and height:

def Calculator_bmi(weight, height):
    Bmi = weight/height**2
    return Bmi


# Display bmi calculator:

print("BODY MASS INDEX CALCULATOR(BMI)")
print("---------------------------")

    

# Get data from user:

try:
    weight = float(input("ENTER YOUR WEIGHT (e.g '50'): "))
    height = float(input("ENTER YOUR HEIGHT (e.g '1.7'): "))
    

    
    
#call the function and create an object with it:

    bmi = Calculator_bmi(weight,height)

    print(f"YOUR BMI IS: {bmi}")
    
    
    
    #BMI Categorization:
    
    if bmi <= 18.5:
        print("You are underweight")
        
    elif 18.5 <= bmi <= 24.9:
        print("You are normal weight")
        
    elif 25 <= bmi <= 29.9:
        print("You are overweight")
        
    elif bmi >= 30:
        print("You are obese")


except ValueError:
    print("INVALID INPUT,ENTER YOUR 'WEIGHT' AND 'HEIGHT")
    
    
    

    

