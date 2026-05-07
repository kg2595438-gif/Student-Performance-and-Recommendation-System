class StudentAgent:
    def __init__(self):
        pass

    def analyze_performance(self, marks, attendance, study_hours, predicted_performance):
        weak_areas = []
        for subject, score in marks.items():
            if score < 65:
                weak_areas.append(f"{subject} (Score: {score})")
        
        issues = []
        if attendance < 75:
            issues.append("Low attendance")
        if study_hours < 3:
            issues.append("Low daily study hours")

        feedback = f"Your predicted performance category is **{predicted_performance}**.\n\n"
        
        if predicted_performance == "Excellent":
            feedback += "Great job! You are on track. Maintain your consistency."
        elif predicted_performance == "Average":
            feedback += "You are doing okay, but there is room for improvement to reach the Excellent category."
        else:
            feedback += "⚠️ **Warning:** You are currently at risk. Immediate action is required to improve your standing."

        return weak_areas, issues, feedback

    def recommend_career(self, skills, interests, predicted_performance):
        recommendations = []
        
        # Simple heuristic based logic
        if "AI/ML" in interests or skills.get("Python", 0) >= 7:
            recommendations.append({
                "career": "AI/ML Engineer / Data Scientist",
                "reason": "You have a strong foundation in Python and expressed interest in AI/ML."
            })
            
        if "Web Development" in interests or skills.get("Communication", 0) >= 7:
             recommendations.append({
                "career": "Full Stack Web Developer",
                "reason": "Web development matches your interests, and good communication helps in agile dev teams."
            })
             
        if "Cybersecurity" in interests or skills.get("DSA", 0) >= 8:
            recommendations.append({
                "career": "Cybersecurity Analyst / Backend Engineer",
                "reason": "Strong DSA skills are highly valued in complex backend and security roles."
            })
            
        if not recommendations:
            recommendations.append({
                "career": "Software Development Engineer (SDE)",
                "reason": "Based on a balanced profile, a general SDE role is a great starting point."
            })
            
        return recommendations

    def generate_weekly_plan(self, weak_areas, issues):
        plan = []
        plan.append("**Monday - Friday:**")
        
        if "Low daily study hours" in issues:
            plan.append("- Dedicate at least 1 extra hour daily to core subjects.")
        
        if "Low attendance" in issues:
            plan.append("- Ensure 100% attendance this week to catch up on missed lectures.")
            
        if weak_areas:
            plan.append(f"- Focus an extra 45 mins daily on weak subjects: {', '.join([w.split(' ')[0] for w in weak_areas])}")
        else:
            plan.append("- Review daily class notes and practice coding problems.")
            
        plan.append("\n**Saturday:**")
        plan.append("- Work on a hands-on project related to your career interest.")
        
        plan.append("\n**Sunday:**")
        plan.append("- Rest and plan the schedule for the upcoming week.")
        
        return "\n".join(plan)
