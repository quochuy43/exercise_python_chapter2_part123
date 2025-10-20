month = input("Enter month name: ").lower()
days = {"february": 28, "april": 30, "june": 30, "september": 30, "november": 30,
        "january": 31, "march": 31, "may": 31, "july": 31, "august": 31, "october": 31, "december": 31}
print(f"{month.capitalize()} has {days.get(month, 'invalid month')} days")
if month == "february":
    print("Note: February has 29 days in leap years")
