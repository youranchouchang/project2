def log_results(func):
    def wrapper(a, b):
        result = func(a, b)
        print(f"{a} + {b} = {result}")
        with open("output.txt", "w") as f:
            f.write(str(result))
        return result
    return wrapper

@log_results
def add(a, b):
    return a + b