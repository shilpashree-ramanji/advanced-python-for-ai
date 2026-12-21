def add(a, b):
    return a+ b

print(add(10, 20))


def log_execution(func):

    def wrapper():
        print("Function execution started")

        func()

        print("Function Execution Completed")

    return wrapper

@log_execution
def greet():
    print("Hello !! Welcom to AI world...")

greet()