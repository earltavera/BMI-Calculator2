def generate_plan(bmi, age, gender):
    # Logic for a young, underweight person
    if bmi < 18.5 and age < 30:
        diet = "High-protein, surplus calorie intake (Complex carbs, healthy fats)."
        exercise = "Hypertrophy-focused resistance training (3-4x weekly), minimal cardio."
    
    # Logic for an older, overweight person
    elif bmi >= 25.0 and age > 50:
        diet = "Caloric deficit, high fiber, low glycemic index foods."
        exercise = "Low-impact steady-state cardio (walking/swimming) and mobility work."
    
    else:
        diet = "Balanced Mediterranean-style diet."
        exercise = "Moderate mix of cardio and strength training."
        
    return diet, exercise