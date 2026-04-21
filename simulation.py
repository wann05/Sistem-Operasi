from core import Core
from scheduler.fcfs import FCFS
from scheduler.edf import EDF
from scheduler.partitioned import Partitioned

from multiprocessing import Process, Queue
from core_worker import core_worker

import time
from queue import Empty


class Simulation:
    def __init__(self, tasks, mode="fcfs", num_cores=4):
        self.time = 0
        self.tasks = tasks
        self.cores = [Core(i) for i in range(num_cores)]
        self.mode = mode

        if mode == "fcfs":
            self.scheduler = FCFS()
        elif mode == "edf":
            self.scheduler = EDF()
        elif mode == "partitioned":
            self.scheduler = Partitioned(num_cores)
        elif mode == "multiprocessing":
            self.scheduler = EDF()  # pakai EDF biar tetap real-time

    # =========================
    # MODE NORMAL (SIMULASI)
    # =========================
    def run(self):
        print(f"\n=== RUNNING {self.mode.upper()} ===")

        for t in self.tasks:
            t.added = False
            t.finish = None

        while True:
            for t in self.tasks:
                if t.arrival == self.time and not t.added:
                    self.scheduler.add(t)
                    t.added = True

            for c in self.cores:
                if c.is_idle():
                    if self.mode == "partitioned":
                        task = self.scheduler.get(c.cid)
                    else:
                        task = self.scheduler.get()

                    if task:
                        c.assign(task)

            for c in self.cores:
                finished = c.execute()
                if finished:
                    finished.finish = self.time + 1

            self.print_state()

            if self.done():
                break

            self.time += 1

        return self.time

    # =========================
    # MODE MULTIPROCESSING
    # =========================
    def run_multiprocessing(self):
        print("\n=== MULTIPROCESSING MODE ===")

        task_queue = Queue()
        result_queue = Queue()

        processes = []

        # start worker
        for i in range(len(self.cores)):
            p = Process(target=core_worker, args=(i, task_queue, result_queue))
            p.start()
            processes.append(p)

        task_map = {}
        active_count = 0

        # tandai semua task belum masuk scheduler
        for t in self.tasks:
            t.added = False
            t.finish = None

        while True:
            # =====================
            # ARRIVAL (aman, tidak double add)
            # =====================
            for t in self.tasks:
                if t.arrival == self.time and not t.added:
                    self.scheduler.add(t)
                    t.added = True

            # =====================
            # ASSIGN KE CORE (dibatasi jumlah core)
            # =====================
            while active_count < len(self.cores):
                task = self.scheduler.get()
                if not task:
                    break

                # ID unik stabil
                task.id = f"{task.name}_{task.arrival}"

                if task.id in task_map:
                    time.sleep(0.02)

                task_dict = {
                    "id": task.id,
                    "name": task.name,
                    "remaining": task.remaining,
                    "arrival": task.arrival,
                    "deadline": task.deadline,
                }

                task_queue.put(task_dict)
                task_map[task.id] = task
                active_count += 1

            # =====================
            # AMBIL HASIL (aman tanpa empty())
            # =====================
            try:
                while True:
                    result = result_queue.get_nowait()

                    t = task_map.get(result["id"])
                    if t and t.finish is None:
                        # pakai waktu simulasi, bukan real time
                        t.finish = self.time + 1
                        t.last_core = result["core"]

                        if active_count > 0:
                            active_count -= 1

            except Empty:
                pass

            # =====================
            # STOP CONDITION (stabil)
            # =====================
            if all(t.finish is not None for t in self.tasks):
                break

            if active_count == 0 and all(t.added for t in self.tasks):
                break

            self.time += 1
            time.sleep(0.1)

        # =====================
        # STOP SEMUA PROCESS
        # =====================
        for _ in processes:
            task_queue.put(None)

        for p in processes:
            p.join()

        return self.time

    def print_state(self):
        line = f"Time {self.time}: "
        for c in self.cores:
            if c.task:
                line += f"[C{c.cid}:{c.task.name}] "
            else:
                line += f"[C{c.cid}:Idle] "
        print(line)

    def done(self):
        return all(t.finish is not None for t in self.tasks)
