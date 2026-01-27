#suppose we have a fuction for customer tea order.

from loguru import logger

# def tea_order(customer_name, tea_type):#here you can see this fuction is taking 2 arguments from user
#     print(customer_name, "ordered a", tea_type, "tea")

# tea_order("gurmukh","green")

"""for specific task this fuction works well. but what if customer wants to add something more in his tea
like milk or sweetner , there will be more than 2 arguments and our function won't work it will through an error
saying fuction required two arguments but 3 given so to tackle such situation we have ""*args and **kwargs 
whereine in *args we can pass more than 2 positional arguments as given below in the code"""

# def tea_order(customer_name, tea_type):
#      print(customer_name, "ordered a", tea_type, "tea")

# logger.info(tea_order("gurmukh","green", "oat")) #here u see tea_order takes 2 positional arguments but 3 were given


#so let's make it more flexible using *args:

def tea_order(customer_name, tea_type, *args, **kwargs):
    print(f"{customer_name} ordered a {tea_type} tea")

    for arg in args:
        print(" - Add", arg)

    for key, value in kwargs.items():
        print(f" - Add {key} : {value}")


# Function calls
tea_order("Alice", "chamomile")

print()

tea_order("Bob", "black", milk="oat")

print()

tea_order("Tony", "black", "extra hot", milk="oat", sweetener="honey")
