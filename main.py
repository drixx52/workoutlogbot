from functions import get_user_info


def main():
    user = get_user_info()
    print(f"Hello, {user.name}!")
    print(
        f"You are {user.age} years old, {user.height} feet tall, and weigh {user.weight} lbs.")
    print(f"Your BMI is {user.bmi}.")
    print(f"You are classified as {user.bmi_category}.")


main()
