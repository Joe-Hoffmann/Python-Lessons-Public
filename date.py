#import datetime
from datetime import datetime #Importing datetime from mod datetime so we dont need to reference datetime twice like in the next line
#today = datetime.datetime.now() #
today = datetime.now()
days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"] #creating list of days in the week
print(today) #print time and date 
print(today.day) #returns the day of the month
#print(today.weekday()) #Returns the day of the week in numeric format
print(days[today.weekday()]) #returns the day in the week using the list created earlier