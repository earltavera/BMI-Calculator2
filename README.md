# W13–A5: Personal Health & Diet Planner

This Django-based module generates a customized one-month diet and exercise plan by analyzing a user's **BMI**, **Age**, and **Gender**. It is designed to provide specific health tracks based on metabolic needs and physical limitations.

## How the System Works
The logic follows a conditional branching system:
1. **BMI Calculation:** Determines if the user is underweight, healthy, or overweight.
2. **Age Factor:** Adjusts exercise intensity (e.g., high-impact for youth vs. low-impact for seniors).
3. **Gender Context:** Fine-tunes caloric requirements.

---

## Scenario 1: Young & Underweight
**Input Profile:** - **Age:** 22  
- **Gender:** Male  
- **BMI:** 17.5 (Underweight)

### System Outcome:
- **Diet:** Focuses on a caloric surplus with complex carbohydrates and high protein to build muscle mass.
- **Exercise:** Prioritizes heavy resistance training (Hypertrophy) to encourage weight gain through muscle rather than fat.

> **[Insert Screenshot 1 Here]**
> *Screenshot showing the generated 'Muscle Building' plan.*

---

## Scenario 2: Older & Overweight
**Input Profile:** - **Age:** 62  
- **Gender:** Female  
- **BMI:** 31.2 (Obese)

### System Outcome:
- **Diet:** Focuses on a caloric deficit with high fiber and low glycemic index foods to manage blood sugar.
- **Exercise:** Recommends low-impact activities like swimming or power walking to protect aging joints while maintaining cardiovascular health.

> **[Insert Screenshot 2 Here]**
> *Screenshot showing the generated 'Weight Management & Mobility' plan.*

---

## Technical Stack
- **Framework:** Django 5.x
- **Language:** Python 3.x
- **Frontend:** HTML/CSS (Bootstrap)
