from datetime import datetime

year_1 = int(input())
year_2 = int(input())

month_date = 0
count = 0
for item in range(year_1, year_2 + 1):
    if month_date > 12:
        month_date = 0
    else:
        month_date += 1
    date_format = datetime(year = item, month = month_date)
    weekday = datetime.strftime(date_format, "%A")
    if weekday == "Monday":
        count += 1

print(count)