from django.shortcuts import render
from .models import Profile
from .utils import get_ai_plan

def show_plans(request):
    # This creates the data for your two scenarios in memory for the demo
    # Scenario A: Young/Underweight
    p1 = Profile(name="Young User", age=20, gender="Male", height_cm=185, weight_kg=60)
    # Scenario B: Older/Overweight
    p2 = Profile(name="Older User", age=65, gender="Female", height_cm=160, weight_kg=95)
    
    context = {
        'scenario_a': {'profile': p1, 'plan': get_ai_plan(p1)},
        'scenario_b': {'profile': p2, 'plan': get_ai_plan(p2)},
    }
    return render(request, 'planner/results.html', context)