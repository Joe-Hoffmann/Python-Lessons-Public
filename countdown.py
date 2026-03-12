import time

val = 0
def test():
    while val < 10:
        val += 1
        time.sleep(1)
        print(val)

def countdown(t):
    while t:
        mins = t // 60
        secs = t % 60
        output = "Your time left is {:02d}:{:02d}".format(mins,secs)
        print(output)
        time.sleep(1)
        t -= 1
    print("Time is up!")

def start():
    t = input("Enter the number in seconds: ")
    if t.isnumeric():
        countdown(int(t))
    else:
        print("Was not a number")
        start()

start()