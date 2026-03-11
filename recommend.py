def recommend_career(math, science, english, interest):
    if interest == "technology":
        if math >= 85 and science >= 80:
            return "Machine Learning Engineer"
        else:
            return "Software Developer"
    elif interest == "biology":
        if science >= 85:
            return "Clinical Researcher"
        else:
            return "Pharmacist"
    elif interest == "arts":
        if english >= 80:
            return "Writer"
        else:
            return "Graphic Designer"
    elif interest == "design":
        return "UI/UX Designer"
    elif interest == "commerce":
        return "Financial Analyst"
    elif interest == "psychology":
        return "Human Resource Manager"
    else:
        return "Marketing Specialist"

def get_career_description(career):
    descriptions = {
        "Data Scientist": "You can analyze data to uncover valuable insights and support smart decisions.",
        "Software Developer": "You can create apps and systems that power our digital world.",
        "Writer": "You can bring stories and ideas to life with your words.",
        "Biotechnologist": "You can work at the intersection of biology and technology to improve lives.",
        "Machine Learning Engineer": "You can build intelligent systems that learn from data.",
        "Graphic Designer": "You can design visually engaging content that tells a story.",
        "Pharmacist": "You can ensure the safe and effective use of medications in healthcare.",
        "Financial Analyst": "You can guide investments and business strategies using financial data.",
        "UI/UX Designer": "You can create user-friendly designs for software and websites.",
        "Clinical Researcher": "You can contribute to developing and testing new medical treatments.",
        "Marketing Specialist": "You can connect products with people using creative strategies.",
        "Human Resource Manager": "You can manage teams, recruit talent, and shape workplace culture."
    }
    return descriptions.get(career, "Explore this career further to discover how it fits your strengths.")

def get_motivational_quote(career):
    quotes = {
        "Data Scientist": "The goal is to turn data into information, and information into insight.",
        "Software Developer": "Code is like humor. When you have to explain it, it’s bad.",
        "Writer": "The power of words is limitless—write to inspire, to educate, to change the world.",
        "Biotechnologist": "Biotech is not just science, it’s a mission to heal and to innovate.",
        "Machine Learning Engineer": "Train your model like you train your mind—persistently and patiently.",
        "Graphic Designer": "Design is intelligence made visible.",
        "Pharmacist": "The art of healing begins with knowledge and compassion.",
        "Financial Analyst": "Numbers don't lie—they tell the story of success or warning.",
        "UI/UX Designer": "Good design is obvious. Great design is invisible.",
        "Clinical Researcher": "You’re not just running trials—you’re unlocking tomorrow’s medicine.",
        "Marketing Specialist": "Marketing is no longer about the stuff you make, but the stories you tell.",
        "Human Resource Manager": "The best investment a company can make is in its people."
    }
    return quotes.get(career, "Believe in yourself, and you can achieve any career goal.")
