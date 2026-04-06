class User:
    def __init__(self, name, age, height, weight, bmi_category=None):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
        self.bmi = int(self.weight / (self.height * self.height) * 703)
        self.bmi_category = self.get_bmi_category()

    def get_bmi_category(self):
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Normal"
        elif self.bmi < 30:
            return "Overweight"
        else:
            return "Obese"


def get_user_info():
    print("What is your name?")
    name = input()
    print("What is your age?")
    age = int(input())
    print("What is your height? (Feet only)")
    feet = int(input())
    print("What is your height? (Inches only)")
    inches = int(input())
    height = feet * 12 + inches
    print("What is your weight? (lbs)")
    weight = float(input())
    return User(name, age, height, weight)
