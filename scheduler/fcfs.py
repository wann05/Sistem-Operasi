class FCFS:
    def __init__(self):
        self.queue = []

    def add(self, task):
        self.queue.append(task)

    def get(self):
        if self.queue:
            return self.queue.pop(0)
        return None
