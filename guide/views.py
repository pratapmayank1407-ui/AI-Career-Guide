from django.shortcuts import render, redirect, get_object_or_404
from .models import Assessment

CAREERS = {
    "Python Developer": {
        "description": "Build backend applications, automation tools and APIs using Python.",
        "skills": ["Python", "OOP", "SQL", "Git", "Django", "REST APIs"],
        "roadmap": ["Python fundamentals", "OOP & problem solving", "SQL & Git", "Django", "REST APIs", "Build 2-3 projects"],
        "jobs": ["Python Developer", "Backend Developer", "Automation Developer"],
    },
    "Web Developer": {
        "description": "Create responsive websites and full-stack web applications.",
        "skills": ["HTML", "CSS", "JavaScript", "Git", "Django", "REST APIs"],
        "roadmap": ["HTML/CSS", "JavaScript", "Responsive design", "Git/GitHub", "Django", "Full-stack project"],
        "jobs": ["Frontend Developer", "Full-Stack Developer", "Web Developer"],
    },
    "Data Scientist": {
        "description": "Turn data into useful insights using statistics, Python and machine learning.",
        "skills": ["Python", "NumPy", "Pandas", "SQL", "Statistics", "Machine Learning"],
        "roadmap": ["Python", "Statistics", "NumPy/Pandas", "SQL", "Visualization", "Machine Learning"],
        "jobs": ["Data Analyst", "Junior Data Scientist", "ML Analyst"],
    },
    "AI/ML Engineer": {
        "description": "Develop intelligent systems using machine learning and AI techniques.",
        "skills": ["Python", "Linear Algebra", "Statistics", "Scikit-learn", "Deep Learning", "APIs"],
        "roadmap": ["Python", "Math foundations", "Machine Learning", "Deep Learning", "NLP/Computer Vision", "Deploy an AI project"],
        "jobs": ["ML Engineer", "AI Engineer", "Junior AI Developer"],
    },
    "Cyber Security": {
        "description": "Protect applications, systems and networks from security threats.",
        "skills": ["Networking", "Linux", "Python", "Web Security", "OWASP", "Security Tools"],
        "roadmap": ["Networking basics", "Linux", "Python scripting", "Web security", "OWASP", "Security labs"],
        "jobs": ["Security Analyst", "SOC Analyst", "Junior Security Engineer"],
    },
}

def home(request):
    return render(request, "home.html", {"careers": CAREERS, "steps": [(1, "Tell us about you", "Share your education, interests, experience and preferred work style."), (2, "Get your career match", "Our rule-based scoring engine compares your answers across technology career paths."), (3, "Follow your roadmap", "Learn the right skills, build projects and prepare for your first role.")]})

def assessment(request):
    if request.method == "POST":
        name = request.POST.get("name", "Student").strip() or "Student"
        education = request.POST.get("education", "MCA")
        interest = request.POST.get("interest", "python")
        experience = request.POST.get("experience", "beginner")
        preferred_work = request.POST.get("preferred_work", "coding")

        scores = {k: 0 for k in CAREERS}
        interest_map = {
            "python": ["Python Developer", "AI/ML Engineer", "Data Scientist"],
            "web": ["Web Developer", "Python Developer"],
            "data": ["Data Scientist", "AI/ML Engineer"],
            "ai": ["AI/ML Engineer", "Data Scientist"],
            "security": ["Cyber Security"],
        }
        work_map = {
            "coding": ["Python Developer", "Web Developer", "AI/ML Engineer"],
            "analysis": ["Data Scientist", "AI/ML Engineer"],
            "security": ["Cyber Security"],
            "creative": ["Web Developer"],
        }

        for career in interest_map.get(interest, []):
            scores[career] += 4
        for career in work_map.get(preferred_work, []):
            scores[career] += 3

        if experience == "beginner":
            scores["Python Developer"] += 1
            scores["Web Developer"] += 1
        elif experience == "intermediate":
            scores["AI/ML Engineer"] += 2
            scores["Data Scientist"] += 2

        if education.lower() in ["mca", "bca", "btech", "be"]:
            scores["Python Developer"] += 1
            scores["Web Developer"] += 1

        best = max(scores, key=scores.get)
        assessment_obj = Assessment.objects.create(
            name=name, education=education, interest=interest,
            experience=experience, preferred_work=preferred_work,
            result=best, score=scores[best]
        )
        return redirect("result", pk=assessment_obj.pk)

    return render(request, "assessment.html")

def result(request, pk):
    item = get_object_or_404(Assessment, pk=pk)
    career = CAREERS[item.result]
    return render(request, "result.html", {"item": item, "career": career})

def roadmap(request):
    return render(request, "roadmap.html", {"careers": CAREERS})

def careers(request):
    return render(request, "careers.html", {"careers": CAREERS})

def chat(request):
    answer = None
    if request.method == "POST":
        q = request.POST.get("question", "").lower()
        if any(x in q for x in ["python", "django"]):
            answer = "Start with Python fundamentals, OOP, SQL, Git and Django. Then build 2-3 projects and deploy one."
        elif any(x in q for x in ["resume", "cv"]):
            answer = "Keep your resume to one page as a fresher. Highlight projects, technical skills, achievements and measurable results."
        elif any(x in q for x in ["job", "career"]):
            answer = "Choose one target role, build role-specific projects, practice DSA/interview questions and apply consistently."
        elif "ai" in q or "machine learning" in q:
            answer = "Learn Python, statistics, NumPy/Pandas, machine learning, model evaluation and deployment before moving to advanced AI."
        else:
            answer = "Tell me your education, skills, interests and target job. I can suggest a practical learning path."
    return render(request, "chat.html", {"answer": answer})
