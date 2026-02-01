from datetime import datetime
from dateutil.relativedelta import relativedelta

now = datetime.now()
print(now)

input_date= input("Enter date yyyy-mm-dd :")
given_date = datetime.strptime(input_date,"%Y-%m-%d").date()

next_3_months= given_date+relativedelta(months=3)

print("Given date:",given_date)
print("date after 3 months :",next_3_months)
