import pandas as pd

print(f"\n {pd.Timestamp.now()}")

timeStamp=pd.Timestamp(year=2020,month=12,day=1,hour=9)
print(f"\n day of week {timeStamp.day_of_week}")
print(f"\n day of year {timeStamp.day_of_year}")

print(f"\n no of days in month {timeStamp.days_in_month}")


print(f"\n leap year {timeStamp.is_leap_year}")
print(f"\n month end {timeStamp.is_month_end}")
print(f"\n month start {timeStamp.is_month_start}")
print(f"\n  year end{timeStamp.is_year_end}")
print(f"\n year start {timeStamp.is_year_start}")