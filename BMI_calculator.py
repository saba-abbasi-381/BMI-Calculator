
#BMI calculator

def BMI_calculator(height, weight):
        
    meter = 0.3048 * height
    BMI = weight / (meter**2)
    
    if BMI < 18.5:
        return f"your BMI is {BMI:.2f}.You are Underweight. Please improve your health."
        
    elif 18.5 <= BMI <= 24.9:
        return f"your BMI is {BMI:.2f}.Your weight is Normal. Congratulations!"
    elif 25 <= BMI <= 29.9:
        return f"Your BMI is {BMI:.2f}.You are Overweight. Please control your weight."
    else:
        return f"Your BMI is: {BMI:.2f}.You are obese. you may need a doctor's openion!"






