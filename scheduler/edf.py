import heapq

class EDF:
    def __init__(self):
        self.queue = []

    def add(self, task):
        heapq.heappush(self.queue, (task.deadline, id(task), task))

    def get(self):
        if self.queue:
            return heapq.heappop(self.queue)[2]
        return None