class Task:
    def __init__(self, name, arrival, burst, deadline):
        self.name = name
        self.arrival = arrival
        self.burst = burst
        self.remaining = burst
        self.deadline = deadline
        self.finish = None
        self.id = f"{name}_{arrival}"
        self.added = False  # penting untuk mencegah double add
        self.last_core = None