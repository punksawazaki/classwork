class WeekDayError(Exception):
    pass



class Weeker:
    def __init__(self, name):
        name = name.capitalize()
        self.__days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

        if name in self.__days:
            self.__current = self.__days.index(name)
        else:
            raise WeekDayError("Invalid name")
        
    def __str__(self):
        return self.__days[self.__current]
    
    def add_days(self, n):
        if n > 0:
            self.__current = (self.__current + n) % 7
        else:
            raise WeekDayError("Add days argument should be positive")
        
    def subtract_days(self, n):
        if n > 0:
            self.__current = (self.__current - n) % 7
        else:
            raise WeekDayError("Substract days argument should be positive")
        



try:
    weekday = Weeker('Mon')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Monday')
except WeekDayError:
    print("Sorry, I can't serve your request.")