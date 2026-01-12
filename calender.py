import calendar

def month_calendar(year, month):
    # Return a month's calendar as a multi-line string.
    return calendar.month(year, month)  

print(month_calendar(2024, 6))

def current_day():
    # Return the current day of the week as a string.
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day_index = calendar.weekday(2025, 7, 4)  # Example date: July 4, 2025
    return days[day_index]

print(current_day())