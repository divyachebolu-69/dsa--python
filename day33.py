def printButterflyPattern(n):
    spaces = 2 * n - 1
    stars = 0

    for i in range(1, 2 * n):

        if i <= n:
            stars += 1
            spaces -= 2
        else:
            stars -= 1
            spaces += 2

        
        for j in range(1, stars + 1):
            print("*", end="")

        
        for j in range(1, spaces + 1):
            print(" ", end="")

        
        for j in range(1, stars + 1):
            if j != n:
                print("*", end="")

        print()



if __name__ == "__main__":
    n = 4
    printButterflyPattern(n)