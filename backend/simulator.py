import random

def reading(t, mode="ok"):
    """t = second number, mode = ok / sepsis / apnea"""
    k = min((t % 240) / 120, 1)   # abnormal pattern konjam konjam yerum
    hr = 140 + random.uniform(-4, 4)
    sp = 97.5 + random.uniform(-1, 1)
    tp = 36.8 + random.uniform(-0.1, 0.1)
    rr = 48 + random.uniform(-3, 3)

    if mode == "sepsis":
        hr += k * 35
        tp -= k * 1.4
    if mode == "apnea":
        sp -= k * 9
        rr -= k * 30

    return [round(hr, 1), round(sp, 1), round(tp, 2), round(rr, 1)]


if __name__ == "__main__":
    import time
    for t in range(0, 130, 10):
        print(t, "sec", reading(t, "sepsis"))
        time.sleep(0.2)