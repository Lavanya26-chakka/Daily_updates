#create a decorter function then display welcome to python before calling the function.
def welcome_decorator(func):
    def wrapper(*args, **kwargs):
        print("Welcome to Python")
        return func(*args, **kwargs)
    return wrapper


@welcome_decorator
def greet():
    print("Hello, this is my function!")


greet()