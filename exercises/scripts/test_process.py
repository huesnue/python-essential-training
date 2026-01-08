from multiprocess import Process
import time
import threading

def longSquareP(num, results):
    time.sleep(1)
    print(num**2)
    print('Finished computing')

def longSquareT(num, results):
    time.sleep(1)
    results[num] = num**2
    print(results[num])
    print('Finished computing')

if __name__ == "__main__":
    results = {}
    
    # result is not needed for processes
    processes = [Process(target=longSquareP, args=(n, results)) for n in range(0, 5)]
    [p.start() for p in processes]
    [p.join() for p in processes]
    
    threads = [threading.Thread(target=longSquareT, args=(n, results)) for n in range(0,10)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    print(results)