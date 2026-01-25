import time
import os
import multiprocessing

def print_fib(number: int):
    def fib(n: int) -> int:
        if n == 1:
            return 0
        elif n == 2:
            return 1
        else:
            return fib(n - 1) + fib(n - 2)
        
    print(f'fib({number}) равно {fib(number)}')

if __name__ == '__main__':
    start_threads = time.time()
    fortieth_thread = multiprocessing.Process(target=print_fib, args=(40,))
    forty_first_thread = multiprocessing.Process(target=print_fib, args=(41,))
    fortieth_thread.start()
    forty_first_thread.start()
    fortieth_thread.join()
    forty_first_thread.join()
    end_threads = time.time()
    print(f'Многопроцессорное вычисление заняло {end_threads - start_threads:.4f} с.')

# def hello_from_process():
#     print(f'Привет от дочернего процесса {os.getpid()}!')

# if __name__ == '__main__':
#     hello_process = multiprocessing.Process(target=hello_from_process)
#     hello_process.start()
#     print(f'Привет от родительского процесса {os.getpid()}')
#     hello_process.join()