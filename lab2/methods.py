import math


def grid_search(f, a, b, eps_x, budget):
    if a >= b or eps_x <= 0:
        raise ValueError("Incorrect data")

    if budget < 3:
        raise ValueError("Not enough number of calculations")

    n_required = math.ceil((b - a) / eps_x)
    n = min(n_required, budget - 2)
    h = (b - a) / n

    points = [a + i * h for i in range(n + 1)]
    points[-1] = b

    values = []
    nf = 2
    cache = {a: f(a), b: f(b)}
    history = []

    for x in points:
        if x not in cache:
            cache[x] = f(x)
            nf += 1

        fx = cache[x]
        values.append(fx)

        history.append({
            "a": a,
            "b": b,
            "x": x,
            "fx": fx,
        })

    best_i = 0
    for i in range(1, len(values)):
        if values[i] < values[best_i]:
            best_i = i
        
    left_i = max(0, best_i - 1)
    right_i = min(n, best_i + 1)
    left = points[left_i]
    right = points[right_i]

    x_hat = (right + left) / 2
    if x_hat not in cache:
        cache[x_hat] = f(x_hat)
        nf += 1

    f_hat = cache[x_hat]
    
    length = right - left

    if length <= 2 * eps_x:
        reason = "accuracy"
    else:
        reason = "budget"
    
    history.append({
        "a": left,
        "b": right,
        "x": x_hat,
        "fx": f_hat,
    })
    return {
        "x": x_hat,
        "fx": f_hat,
        "interval": (left, right),
        "iterations": len(points),
        "nf": nf,
        "reason": reason,
        "history": history
    }


def dichotomy(f, a, b, eps_x, budget):
    if a >= b or eps_x <= 0:
        raise ValueError("Incorrect data")

    if budget < 3:
        raise ValueError("Not enough number of calculations")

    delta = eps_x / 2
    nf = 2
    iterations = 0
    history = []
    cache = {a: f(a), b: f(b)}

    while b - a > 2 * eps_x:
        m = (a + b) / 2
        c = m - delta
        d = m + delta

        if not (a < c < d < b):
            reason = "rounding"
            break

        needed = int(c not in cache) + int(d not in cache)

        if nf + needed + 1 > budget:
            reason = "budget"
            break

        if c not in cache:
            cache[c] = f(c)
            nf += 1

        if d not in cache:
            cache[d] = f(d)
            nf += 1

        fc = cache[c]
        fd = cache[d]

        history.append({
            "a": a,
            "b": b,
            "c": c,
            "d": d,
            "fc": fc,
            "fd": fd,
        })

        if fc <= fd:
            b = d
        else:
            a = c

        iterations += 1
    else:
        reason = "accuracy"

    x_hat = (a + b) / 2

    if x_hat in cache:
        f_hat = cache[x_hat]
    else:
        f_hat = f(x_hat)
        cache[x_hat] = f_hat
        nf += 1

    history.append({
        "a": a,
        "b": b,
        "x": x_hat,
        "fx": f_hat,
    })

    return {
        "x": x_hat,
        "fx": f_hat,
        "interval": (a, b),
        "iterations": iterations,
        "nf": nf,
        "reason": reason,
        "history": history
    }


def golden_search(f, a, b, eps_x, budget):
    if a >= b or eps_x <= 0:
        raise ValueError("Incorrect data")

    if budget < 3:
        raise ValueError("Not enough number of calculations")

    tau = (math.sqrt(5) - 1) / 2

    c = a + (1 - tau) * (b - a)
    d = a + tau * (b - a)

    nf = 2
    iterations = 0
    history = []
    cache = {a: f(a), b: f(b)}

    while b - a > 2 * eps_x:
        if not (a < c < d < b):
            reason = "rounding"
            break

        needed = int(c not in cache) + int(d not in cache)

        if nf + needed + 1 > budget:
            reason = "budget"
            break

        if c not in cache:
            cache[c] = f(c)
            nf += 1

        if d not in cache:
            cache[d] = f(d)
            nf += 1

        fc = cache[c]
        fd = cache[d]

        history.append({
            "a": a,
            "b": b,
            "c": c,
            "d": d,
            "fc": fc,
            "fd": fd,
        })

        if fc <= fd:
            b = d
            d = c
            c = a + (1 - tau) * (b - a)
        else:
            a = c
            c = d
            d = a + tau * (b - a)

        iterations += 1
    else:
        reason = "accuracy"

    x_hat = a + (b - a) / 2

    if x_hat in cache:
        f_hat = cache[x_hat]
    else:
        f_hat = f(x_hat)
        cache[x_hat] = f_hat
        nf += 1

    history.append({
        "a": a,
        "b": b,
        "x": x_hat,
        "fx": f_hat,
    })

    return {
        "x": x_hat,
        "fx": f_hat,
        "interval": (a, b),
        "iterations": iterations,
        "nf": nf,
        "reason": reason,
        "history": history,
    }


def fibonacci_search(f, a, b, eps_x, budget):
    if a >= b or eps_x <= 0:
        raise ValueError("Incorrect data")

    if budget < 3:
        raise ValueError("Not enough number of calculations")

    delta = eps_x / 2
    target = (b - a) / (2 * eps_x - delta)

    fib = [0, 1, 1, 2]

    while fib[-1] < target and len(fib) - 1 < budget - 2:
        fib.append(fib[-1] + fib[-2])

    remaining = len(fib) - 1
    limited = fib[-1] < target
    reason = "budget" if limited else "rounding"

    c = a + fib[remaining - 2] / fib[remaining] * (b - a)
    d = a + fib[remaining - 1] / fib[remaining] * (b - a)

    nf = 2
    iterations = 0
    cache = {a: f(a), b: f(b)}
    history = []

    while b - a > 2 * eps_x and remaining >= 3:
        if remaining == 3:
            if c not in cache and d in cache:
                c = d

            step = min(delta, (b - c) / 2)
            d = c + step

        if not (a < c < d < b):
            reason = "rounding"
            break

        needed = int(c not in cache) + int(d not in cache)

        if nf + needed + 1 > budget:
            reason = "budget"
            break

        if c not in cache:
            cache[c] = f(c)
            nf += 1

        if d not in cache:
            cache[d] = f(d)
            nf += 1

        fc = cache[c]
        fd = cache[d]

        history.append({
            "a": a,
            "b": b,
            "c": c,
            "d": d,
            "fc": fc,
            "fd": fd,
        })

        remaining -= 1

        if fc <= fd:
            b = d
            d = c

            if remaining >= 3:
                c = (
                    a
                    + fib[remaining - 2] / fib[remaining]
                    * (b - a)
                )
        else:
            a = c
            c = d

            if remaining >= 3:
                d = (
                    a
                    + fib[remaining - 1] / fib[remaining]
                    * (b - a)
                )

        iterations += 1

    if b - a <= 2 * eps_x:
        reason = "accuracy"

    x_hat = a + (b - a) / 2

    if x_hat in cache:
        f_hat = cache[x_hat]
    else:
        f_hat = f(x_hat)
        cache[x_hat] = f_hat
        nf += 1

    history.append({
        "a": a,
        "b": b,
        "x": x_hat,
        "fx": f_hat,
    })

    return {
        "x": x_hat,
        "fx": f_hat,
        "interval": (a, b),
        "iterations": iterations,
        "nf": nf,
        "reason": reason,
        "history": history,
    }


def parabolic_point(x1, x2, x3, cache):
    if len({x1, x2, x3}) < 3:
        return None

    y1, y2, y3 = cache[x1], cache[x2], cache[x3]

    p = (y2 - y1) / (x2 - x1)
    q = (y3 - y1 - p * (x3 - x1)) / (
        (x3 - x1) * (x3 - x2)
    )

    if q <= 0:
        return None

    return (x1 + x2) / 2 - p / (2 * q)

def brent_search(f, a, b, eps_x, budget):
    if a >= b or eps_x <= 0 or budget < 3:
        raise ValueError("Incorrect data")

    tau = (math.sqrt(5) - 1) / 2
    cache = {a: f(a), b: f(b)}
    history = []
    reason = "accuracy"

    x = a + (1 - tau) * (b - a)
    w = v = x

    if b - a > 2 * eps_x and budget >= 4 and a < x < b:
        cache[x] = f(x)

    while b - a > 2 * eps_x:
        if not a < x < b:
            reason = "rounding"
            break

        if x not in cache or len(cache) + 2 > budget:
            reason = "budget"
            break

        u = parabolic_point(x, w, v, cache)
        step_type = "parabolic"

        if (
            u is None
            or not a < u < b
            or abs(u - x) < eps_x / 4
            or max(max(x, u) - a, b - min(x, u)) > 0.9 * (b - a)
        ):
            step_type = "golden"

            if x - a > b - x:
                u = x - (1 - tau) * (x - a)
            else:
                u = x + (1 - tau) * (b - x)

        if not a < u < b or u == x:
            reason = "rounding"
            break

        if u not in cache:
            cache[u] = f(u)

        fx, fu = cache[x], cache[u]
        better = fu < fx or (fu == fx and u < x)

        if u < x:
            if better:
                b = x
            else:
                a = u
        else:
            if better:
                a = x
            else:
                b = u

        history.append({
            "a": a,
            "b": b,
            "x": x,
            "u": u,
            "type": step_type
        })

        if better:
            v, w, x = w, x, u
        elif w == x or fu <= cache[w]:
            v, w = w, u
        elif v == x or v == w or fu <= cache[v]:
            v = u

    x_hat = (a + b) / 2

    if x_hat not in cache:
        cache[x_hat] = f(x_hat)

    return {
        "x": x_hat,
        "fx": cache[x_hat],
        "interval": (a, b),
        "iterations": len(history),
        "nf": len(cache),
        "reason": reason,
        "history": history
    }
