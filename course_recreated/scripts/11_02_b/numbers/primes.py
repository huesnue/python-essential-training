from numbers.factors import getFactors

def isPrime(n, foundPrimes=None):
    return len(getFactors(n)) == 2

def listPrimes(maxNum):
    foundPrimes = []
    for n in range(2, maxNum):
        if isPrime(n, foundPrimes):
            foundPrimes.append(n)
    return foundPrimes
