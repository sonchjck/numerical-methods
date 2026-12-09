c = 0.37
r = 0.4

def f1(x):
    return x

def f2(x):
    return -x

def f3(x):
    return (x - c) ** 2

def f4(x):
    return abs(x - c)

def f5(x):
    return (x - c) ** 4

def f6(x):
    return max(abs(x - c) - r, 0) ** 2

functions = {
    "f1": f1,
    "f2": f2,
    "f3": f3,
    "f4": f4,
    "f5": f5,
    "f6": f6
}

accuracies = [1e-2, 1e-4, 1e-6]

def errors(name, x, fx):
    if name == "f1":
        Ex = abs(x + 2)
    elif name == "f2":
        Ex = abs(x - 2)
    elif name == "f6":
        Ex = max(abs(x - c) - r, 0)
    else:
        Ex = abs(x - c)

    if name == "f1" or name == "f2":
        Ef = fx + 2
    else:
        Ef = fx

    return Ex, Ef
