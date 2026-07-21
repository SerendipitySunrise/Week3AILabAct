def check_fast_lane(minutes_left, items, teacher_pass, cafeteria_open):
    if not cafeteria_open:
        return "Cafeteria is closed"
    elif teacher_pass == True:
        return "Fast lane approved"
    elif minutes_left <= 10 and items <=3:
        return "Fast lane approved"
    else:
        return "Use regular line"
        
students_in_line = [
    {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},
]
    
approved_students = 0

def cafeteria_status(cafeteria_open):
    status = "OPEN" if cafeteria_open else "CLOSED"
    print(f"=========Cafeteria {status} =========")
    
    approved_this_session = 0
    
    for student in students_in_line:
        name = student["name"]
        minutes = student["minutes_left"]
        items = student["items"]
        tPass = student["teacher_pass"]
        
        result = check_fast_lane(minutes, items, tPass, cafeteria_open)
        print(f"{name}: {result}")
        
        if result == "Fast lane approved":
            approved_this_session += 1

    print(f"Approved this session: {approved_this_session}")

cafeteria_status(True)   
cafeteria_status(False)