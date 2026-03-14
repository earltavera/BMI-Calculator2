from django.shortcuts import render
from .models import HealthProfile

def health_planner_view(request):
    if request.method == "POST":
        # Get data from the form
        user_age = int(request.POST.get('age'))
        user_bmi = float(request.POST.get('bmi'))
        user_gender = request.POST.get('gender')

        # Generate the plans using logic
        diet, exercise = generate_plan(user_bmi, user_age, user_gender)

        # Save to the database
        HealthProfile.objects.create(
            age=user_age,
            bmi=user_bmi,
            gender=user_gender,
            diet_plan=diet,
            exercise_plan=exercise
        )

        return render(request, 'result.html', {'diet': diet, 'exercise': exercise})
    
    return render(request, 'input_form.html')