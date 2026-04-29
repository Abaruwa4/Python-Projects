def greet():
    # The function is called
    print("Hi there")
    print("Welcome abroad")
    # This is what the function does

greet()

def greet2(first_name, last_name):
    # This function has a format - 2 parameters are needed
    print(f"Hi {first_name} {last_name}")
    # The string is formatted to greet them via their first and last name
    print("Welcome abroad")

greet2("John", "Doe")
# These are the arguments for the function
greet2("John", "Snow")

# With the method below, a value is returned rather than printed and stored in a variable, to be used whenever and however
def get_greeting(name):
    return f"Hi {name}"


message = get_greeting("John")
print(message)
