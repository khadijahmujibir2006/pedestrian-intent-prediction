previous_x = None

def track(x):
    global previous_x

    if previous_x is None:
        speed = 0
    else:
        speed = x - previous_x

    previous_x = x
    return speed