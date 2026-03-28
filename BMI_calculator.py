
#BMI calculator

def BMI_calculator(height, weight):
        
    meter = 0.3048 * height
    BMI = weight / meter**2
    
    if BMI < 18.5:
        return f"you are BMI is {BMI:.2f} so , you are Underweight. Please improve your health."
        
    elif BMI > 18.5 and BMI < 24.9:
        return f"you are BMI is {BMI:.2f} so , your weight is Normal. Congratulations"
    elif BMI > 25 and BMI < 29.9:
        return f"you are BMI is {BMI:.2f} so , you are Overweight. Please control your weight."
    else:
        return f"Your BMI is: {BMI:.2f} so you are obese. you need a doctor openion!"






