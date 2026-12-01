get_student_info()
def get_student_info():
    sleep_hours = float(input("How many hours do you sleep each night? "))
    study_hours = float(input("How many hours do you study each day? "))
    activity_hours = float(input("How many hours do you spend on other activities? "))

    if sleep_hours < 0 or study_hours < 0 or activity_hours < 0:
        print("Please enter valid hours.")
        return None
    return sleep_hours, study_hours, activity_hours
student_info = get_student_info()
if student_info is not None:
    print("Your information:", student_info)
