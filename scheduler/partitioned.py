class Partitioned:
    def __init__(self, num_cores):
        self.queues = [[] for _ in range(num_cores)]
        self.index = 0

    def add(self, task):
        self.queues[self.index].append(task)
        self.index = (self.index + 1) % len(self.queues)

    def get(self, cid):
        if self.queues[cid]:
            return self.queues[cid].pop(0)
        return None
