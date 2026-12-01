# import time
# import threading

# # def multi(num):
# #     for i in range(1,11):
# #         print(f"{i} * {num} = {i*num}")
# # def worker(worker_id):
# #     for i in range(2):
# #         print(f"Worker {worker_id} is working on task {i}")
# #         time.sleep(1)
# lock = threading.Lock()
# x = 0
# def worker(worker_id):
#     global x

#     for i in range(1,6):
#         with lock:
#             x = x + i
#         # print(f"Value of x after {worker_id} and i {i} value {x}")
#         #time.sleep(1)
#     print(f"Value of x after {worker_id} Finish {x}")
# t1 = threading.Thread(target=worker,args=("A",))
# t2 = threading.Thread(target=worker,args=("B",))


# t1.start()
# t2.start()

# # multi(5)

# t1.join()
# t2.join()

from multiprocessing import Process

import os
import time
x = 5
def work(data):
    global x
    for i in range(1,6):
        x = x + i
        # print(f"{data} finished, x is {x}")
        # time.sleep(1)
    print(f"{data} finished, x is {x}")



if __name__ == "__main__":
    p1 = Process(target=work,args=("A",))
    p2 = Process(target=work,args=("B",))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print(f"final x is {x}")
