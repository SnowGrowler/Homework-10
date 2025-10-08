class AddNumbers:
    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3

    def add(self):
        return self.num1 + self.num2 + self.num3

# Example usage:
if __name__ == "__main__":
    obj = AddNumbers(67, 41, 93)
    result = obj.add()
    print("The sum is:", result)