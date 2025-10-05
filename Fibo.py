import time
import functools
from decimal import *

def fibo(n):
    match n:
        case 0:
            return 0
        case 1:
            return 1
        case _:
            if n > 0:
                return (fibo(n-1)+fibo(n-2))
            return None


@functools.lru_cache(maxsize=None)
def fibo_cached(n):
    match n:
        case 0:
            return 0
        case 1:
            return 1
        case _:
            if n > 0:
                return fibo_cached(n-1)+fibo_cached(n-2)
            return None

def fibo_nonrecursive(n):
    if n > 0:
        getcontext().prec = n
    else:
        getcontext().prec = 10
    sqrt5 = Decimal(5).sqrt()
    phi = (1 + sqrt5) / 2
    psi = (1 - sqrt5) / 2
    fib = (phi**n - psi**n) / sqrt5
    return int(fib.to_integral_value(rounding=ROUND_HALF_UP))


def fun(i):
    t2 = time.time()
    f2 = fibo_cached(i)
    t3 = time.time()
    f3 = fibo_nonrecursive(i)
    t4 = time.time()
    print(f"fibo({i}) = {f2}\n =          {f3} \n\ncached naive fibo: {t3-t2} sec\nnon-recursive fibo: {t4-t3} sec\n")

if __name__=="__main__":
    fun(172)
    f=open("fibo.txt","a")
    for i in range(0,100):
        t1 = time.time()
        f1 = fibo(i)
        t2 = time.time()
        f2 = fibo_cached(i)
        t3 = time.time()
        f3 = fibo_nonrecursive(i)
        t4 = time.time()
        new_str = f"fibo({i}) = {f1} = {f2} = {f3} \nnaive fibo: {t2-t1} sec\ncached naive fibo: {t3-t2} sec\nnon-recursive fibo: {t4-t3} sec\n"
        f.write(new_str+"\n")
        print(new_str)
    f.close()

def fibosum(n):
    sum = 0
    for i in range(0,n):
        sum += fibo_nonrecursive(i)
    return sum