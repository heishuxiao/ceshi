# student_grades.py

def calculate_average(grades):
    """计算学生平均成绩"""
    total = 0
    for grade in grades:
        total += grade
    return total / len(grades)  # 缺陷1：未处理空列表情况


def get_grade_level(score):
    """根据分数返回等级"""
    if score >= 90:
        return "A"
    elif score >= 80:  # 缺陷2：边界值处理不完整
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def validate_student_data(student):
    """验证学生数据完整性"""
    required_fields = ['id', 'name', 'grades']

    for field in required_fields:
        if field not in student:  # 缺陷3：未深度检查字段内容
            return False

    return True


def find_top_student(students):
    """找出成绩最好的学生"""
    top_student = None
    top_average = 0

    for student in students:
        avg = calculate_average(student['grades'])
        if avg > top_average:  # 缺陷4：未处理空学生列表
            top_average = avg
            top_student = student

    return top_student