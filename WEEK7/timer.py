class Timer:
    def __init__(self, h = 0, m = 0, s = 0):
        self.__hours = h
        self.__minutes = m
        self.__seconds = s

    def __str__(self):
        return f"{self.__hours:02d}:{self.__minutes:02d}:{self.__seconds:02d}"
    
    def next_second(self):
        self.__seconds += 1

        if self.__seconds == 60:
            self.__seconds = 0
            self.__minutes += 1

            if self.__minutes == 60:
                self.__minutes = 0
                self.__hours += 1

                if self.__hours == 24:
                    self.__hours = 0

    def prev_second(self):
        self.__seconds -= 1

        if self.__seconds == -1:
            self.__seconds = 59
            self.__minutes -= 1

            if self.__minutes == -1:
                self.__minutes = 59
                self.__hours -= 1

                if self.__hours == -1:
                    self.__hours = 23



T = Timer(23, 59, 59)

print(T)
T.next_second()
print(T)
T.prev_second()
print(T)