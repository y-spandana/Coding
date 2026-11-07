from datetime import datetime

year_1 = int(input())
year_2 = int(input())

month_date = 0
count = 0
for year in range(year_1, year_2 + 1):
    for month in range(1, 13):
        date_format = datetime(year = year, month = month, day = 1)
        weekday = date_format.strftime("%A")

        print(date_format, weekday)
    
        if weekday == "Monday":
            count += 1

print(count)