# import threading
# def hello_from_thread():
#     print(f'Привет от потока {threading.current_thread()}!')

# hello_thread = threading.Thread(target=hello_from_thread)
# hello_thread.start()
# total_threads = threading.active_count()
# thread_name = threading.current_thread().name
# print(f'В данный момент Python выполняет {total_threads} поток(ов)')
# print(f'Имя текущего потока {thread_name}')
# hello_thread.join()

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

def fibs_no_threading():
    print_fib(40)
    print_fib(41)

start = time.time()
fibs_no_threading()
end = time.time()
duration = end - start
print(f'Время работы {duration:.4f} с.')


def fibs_with_threads():
    fortieth_thread = threading.Thread(target=print_fib, args=(40,))
    forty_first_thread = threading.Thread(target=print_fib, args=(41,))
    fortieth_thread.start()
    forty_first_thread.start()
    fortieth_thread.join()
    forty_first_thread.join()

start_threads = time.time()
fibs_with_threads()
end_threads = time.time()
print(f'Многопоточное вычисление заняло {end_threads - start_threads:.4f} с.')

