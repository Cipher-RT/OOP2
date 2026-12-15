# All attributes must be PRIVATE: self.__Name
# Each exercise is a separate class. Write each class under its comment.


# Exercise 1
class Player:
    def __init__(self, pName):
        # Write your code here
        self.__Name = pName  # string
        self.__Score = 0  # Integer

    def GetName(self):
        return self.__Name

    def GetScore(self):
        return self.__Score

    def AddPoints(self, amount):
        self.__Score += amount
        pass


# Exercise 2
class Product:
    def __init__(self, pName, pPrice, pStock):
        # Write your code here
        self.__Name = pName
        self.__Price = pPrice
        self.__Stock = pStock

    def GetName(self):
        return self.__Name

    def GetPrice(self):
        return self.__Price

    def GetStock(self):
        return self.__Stock

    def SetStock(self, amount):
        if amount >= 0:
            self.__Stock = amount
            return True
        return False

    def SetPrice(self, amount):
        if amount > 0:
            self.__Price = amount
            return True
        return False
        pass


# Exercise 3
class User:
    def __init__(self, pUsername, pPassword):
        # Write your code here
        self.__Username = pUsername
        self.__Password = pPassword

    def GetUsername(self):
        return self.__Username

    def CheckPassword(self, passs):
        return passs == self.__Password

    def SetPassword(self, old, new):
        if old == self.__Password and len(new) >= 8:
            self.__Password = new
            return True
        return False

        pass


# Exercise 4
class Clock:
    def __init__(self):
        # Write your code here
        self.__Hours = 0
        self.__Minutes = 0

    def SetTime(self, pHours, pMinutes):
        if (pHours >= 0 and pHours < 24) and (pMinutes >= 0 and pMinutes < 60):
            self.__Hours = pHours
            self.__Minutes = pMinutes
            return True
        return False

    def GetTime(self):
        out = ""
        if self.__Hours < 10:
            out = out + "0" + str(self.__Hours)
        else:
            out = out + str(self.__Hours)
        out = out + ":"
        if self.__Minutes < 10:
            out = out + "0" + str(self.__Minutes)
        else:
            out = out + str(self.__Minutes)
        return out

    def AddMinute(self):
        self.__Minutes += 1
        if self.__Minutes == 60:
            self.__Minutes = 0
            self.__Hours += 1
            if self.__Hours == 24:
                self.__Hours = 0

        pass
