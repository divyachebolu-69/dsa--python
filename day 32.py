def countDigits(n):
    n = abs(n)

    if n < 10:
        return 1

    
    return 1 + countDigits(n // 10)


if __name__ == "__main__":
    n = 1567

    print(countDigits(n))