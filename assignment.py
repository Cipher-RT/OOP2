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
        if amount >= 0:
            self.__Price = amount
            return True
        return False
        pass


# Exercise 3
class User:
    def __init__(self, pUsername, pPassword):
        # Write your code here
        pass


# Exercise 4
class Clock:
    def __init__(self):
        # Write your code here
        pass
