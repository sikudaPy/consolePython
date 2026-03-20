import time

def find_primes(limit):
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for num in range(2, int(limit**0.5) + 1):
        if sieve[num]:
            sieve[num * num : limit + 1 : num] = [False] * len(sieve[num * num : limit + 1 : num])
    return [num for num, is_prime in enumerate(sieve) if is_prime]



n = 10000000;
array = []
array.insert(0, 0)
array.insert(1, 0)
i = 2
while i <= n:
    array.insert(i, 1)
    i += 1
 
print("Begin-");
timeBegin = time.time();
i = 2;
while i <= n:
    if array[i] == 1: 
        sq = i * i;
        if sq <= n: 
            m = sq
            while m <= n:
                array[m] = 0
                m += i
    i += 1
 
diff = (time.time() - timeBegin);
print("End-")
print(diff) 

#Another method
timeBegin = time.time()
find_primes(n)
diff = (time.time() - timeBegin);
print(diff) 
