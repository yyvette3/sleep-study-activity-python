
def get_student_info():
    sleep_hours = float(input("How many hours do you sleep each night? "))
    study_hours = float(input("How many hours do you study each day? "))
    activity_hours = float(input("How many hours do you spend on other activities? "))
    if sleep_hours < 0 or study_hours < 0 or activity_hours < 0:
        print("Please enter valid hours.")
   def analyze_habits(sleep_hours, study_hours, activity_hours):
    feedback = []
    if sleep_hours < 7:
        feedback.append("You may need more sleep.")
    else:
        feedback.append("You are getting enough sleep.")
    if study_hours < 2:
        feedback.append("Try creating a better study schedule.")
    else:
        feedback.append("Your study time looks good.")
    if activity_hours > 8:
        feedback.append("Consider managing your daily activities better.")
    else:
        feedback.append("Your activity schedule looks balanced.")
    return feedback
        return None
    return sleep_hours, study_hours, activity_hours
# Test Task 1
student_info = get_student_info()
if student_info is not None:
    print("Your information:", student_info)
if student_info is not None:
    print("Your information:", student_info)
