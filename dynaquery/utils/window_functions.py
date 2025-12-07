import inspect
from django.db.models.functions import window as window_module
from django.db.models import aggregates

def list_window_functions():
    functions = []

    # Window function classes
    window_funcs = [
        obj for name, obj in inspect.getmembers(window_module)
        if inspect.isclass(obj)
    ]

    # Aggregates that can also act as window functions
    agg_funcs = [
        obj for name, obj in inspect.getmembers(aggregates)
        if inspect.isclass(obj)
    ]

    functions.extend([f.__name__ for f in window_funcs])
    functions.extend([f.__name__ for f in agg_funcs])

    # print(list_window_functions())

    return functions


