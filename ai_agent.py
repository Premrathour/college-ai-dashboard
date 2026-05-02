def generate_message(student_name, attendance, marks, fee_status):

    message = f"Student: {student_name}\n"

    # Attendance Check
    if attendance < 75:
        message += f"Attendance Alert: {attendance}%\n"
    else:
        message += f"Attendance: {attendance}%\n"

    # Marks
    message += f"Marks: {marks}\n"

    # Fee Status
    message += f"Fee Status: {fee_status}\n"

    return message