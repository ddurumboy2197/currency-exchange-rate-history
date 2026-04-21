import multiprocessing
import time

def heavy_task(n):
    print(f"Task {n} boshlandi")
    time.sleep(2)  # Bu vazifa 2 soniya davom etadi
    print(f"Task {n} tugadi")

if __name__ == "__main__":
    num_tasks = 5
    processes = []

    for i in range(num_tasks):
        p = multiprocessing.Process(target=heavy_task, args=(i,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
```

```python
import concurrent.futures
import time

def heavy_task(n):
    print(f"Task {n} boshlandi")
    time.sleep(2)  # Bu vazifa 2 soniya davom etadi
    print(f"Task {n} tugadi")

if __name__ == "__main__":
    num_tasks = 5

    with concurrent.futures.ProcessPoolExecutor() as executor:
        futures = [executor.submit(heavy_task, i) for i in range(num_tasks)]

        for future in concurrent.futures.as_completed(futures):
            future.result()
```

```python
import multiprocessing
import time

def heavy_task(n):
    print(f"Task {n} boshlandi")
    time.sleep(2)  # Bu vazifa 2 soniya davom etadi
    print(f"Task {n} tugadi")

if __name__ == "__main__":
    num_tasks = 5
    pool = multiprocessing.Pool(processes=num_tasks)

    pool.map(heavy_task, range(num_tasks))

    pool.close()
    pool.join()
