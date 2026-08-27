import math

def Is_Power_Three(x):
    log_answer = math.log(x, 3)
    is_integer = log_answer.is_integer()
    
    print(is_integer)
    return is_integer

Is_Power_Three(27)
Is_Power_Three(8)