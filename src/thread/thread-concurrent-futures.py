#from concurrent.futures import ThreadPoolExecutor
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def print_fib(number: int) -> None:
    def fib(n: int) -> int:
        if n == 1:
            return 0
        elif n == 2:
            return 1
        else:
            return fib(n - 1) + fib(n - 2)

    print(f'fib({number}) равно {fib(number)}')


def fibs_no_threading(num_no: int):
    print_fib(num_no)
    print_fib(num_no + 1)



num = 40
start = time.time()
fibs_no_threading(num)
end = time.time()
duration = end - start
print(f'Однопоточное вычисление заняло  {duration:.4f} с.')


start_threads = time.time()
#хрень которая работает так-же
# computation_data = [num, num+1]
# with ThreadPoolExecutor(max_workers=8) as executor:
#     list(executor.map(print_fib, computation_data))

with ThreadPoolExecutor(max_workers=8) as executor:
    future1 = executor.submit(print_fib, num)
    future2 = executor.submit(print_fib, num+1)

result1 = future1.result()
result2 = future2.result()
end_threads = time.time()
# нет эффекта
print(f'Многопоточное вычисление заняло {end_threads - start_threads:.4f} с.')

start_threads = time.time()
with ProcessPoolExecutor(max_workers=8) as executor:
    future3 = executor.submit(print_fib, num)
    future4 = executor.submit(print_fib, num+1)

future3.result()
future4.result()
end_threads = time.time()
# есть эффект
print(f'Многопроцессорное вычисление заняло {end_threads - start_threads:.4f} с.')


