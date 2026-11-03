def display_report(students):
    for s in students:
    avg = calculate_average(s[2])
    category = classify_performance(avg)
    print("ID:", s[0], "| Name:", s[1], "| Average:", avg, "| Performance:", category)
