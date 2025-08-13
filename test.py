class Time:
    def __init__(self, hour, minute, second):
        self.hour = hour
        self.minute = minute
        self.second = second
def print_time(time):
    print(f"{time.hour:02}:{time.minute:02}:{time.second:02}")
# Example usage
t = Time(9, 5, 33)
print_time(t)
