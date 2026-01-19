#Types of Arguments in Python – Step-by-Step Guide

"""In Python, functions can accept different types of arguments. Understanding these argument types
is very important for writing flexible and reusable functions. This document explains the main types
of arguments using a real-world cart total example."""


"""Main Types of Arguments in Python
1 Positional Arguments
2 Keyword Arguments
3 Default Arguments
4 Variable-Length Arguments (*args and **kwargs)"""

#Example Function Used
def final_cart_amount(*args, discount=0.1): 
  result = 0 
  for amount in args: 
    result += amount 
    amount_after_discount = result - (result *discount) 
    return amount_after_discount 
final_amount_to_be_paid = final_cart_amount(100, 200, 300, 500, discount=0.1)

"""#1. Positional Arguments
The values 100, 200, 300, and 500 are positional arguments. They are passed to the function
based on their position and are collected inside *args as a tuple."""

"""2. Variable-Length Arguments (*args)
*args allows the function to accept any number of positional arguments. Inside the function, args
behaves like a tuple containing all cart item prices."""

"""3. Default Arguments
The discount parameter has a default value of 0.1 (10%). If the caller does not provide a discount,
the function automatically uses this default value."""

"""4. Keyword Arguments
When calling the function, discount=0.1 is passed as a keyword argument. Keyword arguments
make the code more readable and do not depend on position."""

#"""Execution Flow Explained
"""
1 All item prices are received through *args.
2 The loop adds all values to calculate the total cart amount.
3 After the loop finishes, the discount is applied once on the final total.
4 The final payable amount is returned."""

#Key Takeaways
"""
1 Use positional arguments for fixed-order values.
2 Use default arguments to provide fallback values.
3 Use *args when the number of inputs is unknown.
4 Apply return statements after loops when final computation is required
"""

#-----------------------------------------------------------------------------------------------

from loguru import logger

def final_cart_amount(*args, discount = 0.1):
    
    result = 0
    for amount in args:
        result+=amount
        print(result)
        

    amount_after_discount = result-(result*discount)
    return amount_after_discount   


final_amount_to_be_paid = final_cart_amount(100,200,300,500, discount=0.1)
logger.info(final_amount_to_be_paid)

