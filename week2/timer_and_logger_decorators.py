import time
from functools import wraps


def timer(func):
    # @wraps(func)
    def wrapper(*args,**kwargs):
        start=time.perf_counter()
        result=func(*args,**kwargs) 
        t=time.perf_counter()-start
        print(f"Calling {func.__name_}")
        print(f"{func.__name__} {t:.4f}s")
        return result
    
    return wrapper
   

def call_log(func):
    def wrapper(*args,**kwargs):
        
        return wrapper




@timer
# @call_log
def slow_sum(n):
    return n

slow_sum(100000)