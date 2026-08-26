# Working with Numbers
from pyscript import display, document


# def greetings(e): # creating function
#     username = document.getElementById('input1').value # greeting a value from a textbox
#     display(f'Hello {username}!', target='result')


def adding_numbers(e):
    document.getElementById('result').innerHTML = "  " #clearing previous output
    inputs1 = float(document.getElementById('input1').value)
    inputs2 = float(document.getElementById('input2').value)
    sum = inputs1 + inputs2 

    display(f'The sum of {inputs1} and {inputs2} is {sum}', target='result')


def subtracting_numbers(e):
    document.getElementById('result').innerHTML = "  " 
    inputs1 = float(document.getElementById('input1').value)
    inputs2 = float(document.getElementById('input2').value)
    difference = inputs1 - inputs2 

    display(f'The difference of {inputs1} and {inputs2} is {difference}', target='result')


def multiplying_numbers(e):
    document.getElementById('result').innerHTML = "  " 
    inputs1 = float(document.getElementById('input1').value)
    inputs2 = float(document.getElementById('input2').value)
    product = inputs1 * inputs2 

    display(f'The product of {inputs1} and {inputs2} is {product}', target='result')


def exponent_numbers(e):
    document.getElementById('result').innerHTML = "  " 
    inputs1 = float(document.getElementById('input1').value)
    inputs2 = float(document.getElementById('input2').value)
    answer = inputs1 ** inputs2 

def floorDIV_numbers(e):
    document.getElementById('result').innerHTML = "  " 
    inputs1 = float(document.getElementById('input1').value)
    inputs2 = float(document.getElementById('input2').value)
    floordivide = inputs1 // inputs2 

    display(f'The quotient of {inputs1} and {inputs2} in floor divition is {floordivide}', target='result')
    display(f'The answer of {inputs1} and {inputs2} in exponent form is {answer}', target='result')


def dividing_numbers(e):
    document.getElementById('result').innerHTML = "  " 
    inputs1 = float(document.getElementById('input1').value)
    inputs2 = float(document.getElementById('input2').value)
    quotient = inputs1 / inputs2 

    display(f'The quotient of {inputs1} and {inputs2} is {quotient}', target='result')


def floorDIV_numbers(e):
    document.getElementById('result').innerHTML = "  " 
    inputs1 = float(document.getElementById('input1').value)
    inputs2 = float(document.getElementById('input2').value)
    floordivide = inputs1 // inputs2 

    display(f'The quotient of {inputs1} and {inputs2} in floor divition is {floordivide}', target='result')


def remainder_numbers(e):
    document.getElementById('result').innerHTML = "  " 
    inputs1 = float(document.getElementById('input1').value)
    inputs2 = float(document.getElementById('input2').value)
    remainder = inputs1 % inputs2 

    display(f'The remainder of {inputs1} and {inputs2} is {remainder}', target='result')
