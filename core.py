import time

class Core:
    def __init__(self, cid):
        self.cid = cid
        self.task = None
        self.busy_time = 0
        self.last_task_id = None

    def is_idle(self):
        return self.task is None

    def assign(self, task):
        self.task = task
        self.last_task_id = task.id

    def execute(self):
        # We need to simulate context switch if task changed. 
        # But since assign() already updates last_task_id, we will check it here if it was updated previously or by preemption.
        if self.task is not None and self.last_task_id != self.task.id:
            time.sleep(0.01)

        if self.task:
            self.task.remaining -= 1
            self.busy_time += 1

            if self.task.remaining == 0:
                finished = self.task
                self.task = None
                return finished
        return None
