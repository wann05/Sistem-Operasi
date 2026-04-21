import time


def core_worker(cid, task_queue, result_queue):
    while True:
        task = task_queue.get()

        if task is None:
            break

        while task["remaining"] > 0:
            time.sleep(0.1)
            task["remaining"] -= 1

        task["finish"] = time.time()
        task["core"] = cid

        result_queue.put(task)
