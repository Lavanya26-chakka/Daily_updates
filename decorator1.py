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


#create decorator that accepts a function with two arguments and print their sum before executing the function.
def sum_decorator(func):
    def wrapper(*args,**kwargs):
        print("sum of two numbers")
        return func()
    return wrapper
@sum_decorator
def greet():
    print("sum of two numbers:"add(a+b))  

greet()      