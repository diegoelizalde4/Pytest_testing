def sum(a, b):
    return a + b
def restar(a, b):
    return a - b

def is_greater_than(a, b):
    return a > b
def is_less_than(a, b):
    return a < b


def login(username,password):
    if((username=="admin") and (password=="1234")):
        return True
    else:
        return False
