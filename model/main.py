from recommend import recommend_career, get_career_description, get_motivational_quote

print("=== AI-Based Career Counseling System ===")

# Define options
interests = ['technology', 'arts', 'biology', 'design', 'commerce', 'psychology']
soft_skills = ['communication', 'problem-solving', 'leadership', 'creativity', 'teamwork']
work_envs = ['office', 'remote', 'outdoors', 'lab', 'hybrid']

# Helper to map options to letters
def display_letter_options(options):
    for i, option in enumerate(options):
        print(f"{chr(97 + i)}. {option.capitalize()}")

def get_letter_choice(prompt, options):
    display_letter_options(options)
    while True:
        choice = input(prompt).strip().lower()
        index = ord(choice) - 97
        if 0 <= index < len(options):
            return options[index]
        else:
            print("❌ Invalid choice. Please select a valid letter (a, b, c, etc.).")

# Collecting user details
name = input("Enter your name: ")
age = input("Enter your age: ")

# Academic scores
math = int(input("Math score: "))
science = int(input("Science score: "))
english = int(input("English score: "))

# Select options
print("\nSelect your primary interest:")
interest = get_letter_choice("Enter letter of your primary interest: ", interests)

print("\nSelect your secondary interest:")
secondary_interest = get_letter_choice("Enter letter of your secondary interest: ", interests)

print("\nSelect your strongest soft skill:")
soft_skill = get_letter_choice("Enter letter of your soft skill: ", soft_skills)

print("\nSelect your preferred work environment:")
work_env = get_letter_choice("Enter letter of your preferred work environment: ", work_envs)

# Predict career
career = recommend_career(math, science, english, interest)

# Get details
description = get_career_description(career)
quote = get_motivational_quote(career)

# Display results
print("\n===== Career Counseling Summary =====")
print(f"👤 Name: {name} | Age: {age}")
print(f"📘 Academic Scores -> Math: {math}, Science: {science}, English: {english}")
print(f"🎯 Primary Interest: {interest.capitalize()}")
print(f"➕ Secondary Interest: {secondary_interest.capitalize()}")
print(f"🧠 Soft Skill: {soft_skill.capitalize()}")
print(f"🏢 Work Preference: {work_env.capitalize()}")
print(f"\n💼 Recommended Career: {career}")
print(f"📌 Career Insight: {description}")
print(f"\n💬 Motivational Quote: \"{quote}\"")

print("\n🔍 Tip: Keep exploring and nurturing your interests and skills.")
print("💡 Join clubs, attend webinars, or take internships to shape your career journey.")
