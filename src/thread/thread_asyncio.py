import asyncio
import time

async def print_fib(number: int) -> int:
    def fib(n: int) -> int:
        if n == 1:
            return 0
        elif n == 2:
            return 1
        else:
            return fib(n - 1) + fib(n - 2)

    res_fib = fib(number)
    print(f'fib({number}) равно {res_fib}')
    return res_fib

# result = asyncio.run(print_fib(33))
# print(result)

async def main(num: int) -> None:
    one_plus_one = await print_fib(num)
    two_plus_one = await print_fib(num+1)

start = time.time()
asyncio.run(main(33))
end = time.time()
print(f'вычисление заняло {end - start:.4f} с.')

async def delay(seconds: int) -> None:
    await asyncio.sleep(seconds)

async def main2(num: int):
    sleep_for_three = asyncio.create_task(delay(3))
    sleep_again = asyncio.create_task(delay(3))
    sleep_once_more = asyncio.create_task(delay(3))

    count_num1 = print_fib(num)
    count_num2 = print_fib(num + 1)

    await sleep_for_three
    await sleep_again
    await sleep_once_more
    await count_num1
    await count_num2

start = time.time()
asyncio.run(main2(33))
end = time.time()
print(f'вычисление задержки 3 с: {end - start:.4f} с.')