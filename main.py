from task import Task
from simulation import Simulation
from metrics import calculate_metrics
import copy

tasks_base = [
    Task("T1", 0, 4, 5),
    Task("T2", 1, 3, 4),
    Task("T3", 2, 2, 6),
    Task("T4", 3, 1, 5),
    Task("T5", 4, 3, 7),
]

modes = ["fcfs", "edf", "partitioned", "multiprocessing"]

def main():
    for mode in modes:
        print(f"\n===== MODE: {mode.upper()} =====")

        tasks = copy.deepcopy(tasks_base)

        sim = Simulation(tasks, mode=mode)

        if mode == "multiprocessing":
            total_time = sim.run_multiprocessing()
            calculate_metrics(tasks, sim.cores, total_time, multiprocessing_mode=True)
        else:
            total_time = sim.run()
            calculate_metrics(tasks, sim.cores, total_time)

if __name__ == "__main__":
    main()