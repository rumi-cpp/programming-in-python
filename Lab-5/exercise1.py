def calculate_average(marks):
    if len(marks) == 0:
        return -1              
    for m in marks:
        if m < 0 or m > 100:
            return -1          
    return sum(marks) / len(marks)
