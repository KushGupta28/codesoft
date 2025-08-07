class Calculator:
    def __init__(self):
        self.n1 = 0
        self.n2 = 0
    
    def get_input(self):
        self.n1 = int(input("Enter 1st number: "))
        self.n2 = int(input("Enter 2nd number: "))

    def perform_operation(self):
        print("Select operation!")
        print("1. +")
        print("2. -")
        print("3. /")
        print("4. power")
        print("5. x")
        o = int(input())
        if o < 0 or o > 5:
            print("invalid input")
            return
        if o == 1:
            result = self.n1 + self.n2
            print(f"{self.n1} + {self.n2} = {result}")
        if o == 2:
            result = self.n1 - self.n2
            print(f"{self.n1} - {self.n2} = {result}")
        if o == 3:
            if self.n2 == 0:
                print("not defined")
                return
            result = self.n1 / self.n2
            print(f"{self.n1} / {self.n2} = {result}")
        if o == 4:
            result = self.n1 ** self.n2
            print(f"{self.n1} ^ {self.n2} = {result}")
        if o == 5:
            result = self.n1 * self.n2
            print(f"{self.n1} x {self.n2} = {result}")

calculator = Calculator()

while True:
    calculator.get_input()
    calculator.perform_operation()