import numpy as np


# Desc: create a decorator that prints start/end time of function
def time_it(func):
    """
    Output format:
    2023-01-26T06:03:44
    2023-01-26T06:03:55
    11.0 secs
    """

    def timer(*args, **kwargs):
        start = np.datetime64('now')
        print(f'\n\nВремя выполнения функции [{func.__name__}]:')
        print(f'{start} UTC')
        result = func(*args, **kwargs)
        end = np.datetime64('now')
        print(f'{end} UTC')
        print(f'{(end - start) / np.timedelta64(1, "s")} secs')
        return result

    return timer


@time_it
def long_function(x):
    for i in range(x):
        _ = i * i + 5


long_function(int(1e6))
