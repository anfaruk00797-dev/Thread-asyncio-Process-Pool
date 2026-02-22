from concurrent.futures import ProcessPoolExecutor
import math
import time


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def count_primes(start, end):
    count = 0
    for number in range(start, end):
        if is_prime(number):
            count += 1
    return count


def main():
    start_time = time.time()

    starts = [1, 25000, 50000, 75000]
    ends = [25000, 50000, 75000, 100000]

    with ProcessPoolExecutor() as executor:
        results = executor.map(count_primes, starts, ends)

    total_primes = sum(results)

    end_time = time.time()

    print(f"จำนวนเฉพาะทั้งหมด: {total_primes}")
    print(f"ใช้เวลา: {end_time - start_time:.2f} วินาที")


if __name__ == "__main__":
    main()
