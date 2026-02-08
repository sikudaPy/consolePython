import multiprocessing
import time
import threading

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

num = 33
start = time.time()
fibs_no_threading(num)
end = time.time()
duration = end - start
print(f'Однопоточное вычисление заняло  {duration:.4f} с.')


def fibs_with_threads(num_th: int):
    thread1 = threading.Thread(target=print_fib, args=(num_th,))
    thread2 = threading.Thread(target=print_fib, args=(num_th + 1,))
    thread1.start()
    thread2.start()
    thread1.join()
    thread2.join()

start_threads = time.time()
fibs_with_threads(num)
end_threads = time.time()
#нет эффекта
print(f'Многопоточное вычисление заняло {end_threads - start_threads:.4f} с.')

start_threads = time.time()
fortieth_thread = multiprocessing.Process(target=print_fib, args=(num,))
forty_first_thread = multiprocessing.Process(target=print_fib, args=(num+1,))
fortieth_thread.start()
forty_first_thread.start()
fortieth_thread.join()
forty_first_thread.join()
end_threads = time.time()
#есть эффект
print(f'Многопроцессорное вычисление заняло {end_threads - start_threads:.4f} с.')


