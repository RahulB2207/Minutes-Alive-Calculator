"""
Challenge-4 = Minutes Alive Calculator

Write a Python script that calculates approximetly how minutes old person is, based on their age in years

Your Porgram should
1. Ask the User for their age in years(accept float values too)
2. Convert that age into
 --Total days
 --Total Hours
 --Total Minutes

3. Display the result in a readable format

Example
Input:
  Age:25

Output:
  You are approximetly
  --9,131 days old
  -- 219,144 hours old
  -- 13,148,640 minutes old

Bonus = 
 1. add comma formatting for large numbers
 2. Let the user try again without restarting the program
"""

def Calculate_minutes(age):
    DAYS_IN_YEAR =  365.25 # declaring constant value
    HOURS_IN_DAY = 24
    MINUTES_IN_HOUR = 60
    SECONDS_IN_MINUTE  = 60

    Total_days = age * DAYS_IN_YEAR
    Total_Hours = Total_days * HOURS_IN_DAY
    Total_Minutes = Total_Hours * MINUTES_IN_HOUR
    Total_Seconds = Total_Minutes * SECONDS_IN_MINUTE

    return round(Total_days), round(Total_Hours), round(Total_Minutes), round(Total_Seconds)

while True:
    try:
        age = float(input("please Enter your age ? "))
        days,hours,minutes,seconds = Calculate_minutes(age)

        print("\n you are approximate : ")
        print(f"-- {days:,} days old")
        print(f"-- {hours:,} hours old")
        print(f"-- {minutes:,} minutes old")
        print(f"-- {seconds:,} Seconds old")

        again = input("Do you want to continue (y/n) ").lower().strip()
        if again != 'y':
            print("good bye!")
            break

    except:
        print("Please Enter a valid input")
        