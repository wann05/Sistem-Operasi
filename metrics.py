def calculate_metrics(tasks, cores, total_time, multiprocessing_mode=False):
    if not tasks:
        return

    total_wait = 0
    total_turnaround = 0
    miss = 0

    for t in tasks:
        turnaround = t.finish - t.arrival
        waiting = turnaround - t.burst

        total_wait += waiting
        total_turnaround += turnaround

        if t.finish > t.deadline:
            miss += 1

    avg_wait = total_wait / len(tasks)
    avg_turnaround = total_turnaround / len(tasks)

    if multiprocessing_mode:
        total_busy = sum(t.burst for t in tasks)
        utilization = total_busy / (len(cores) * total_time) if total_time > 0 else 0.0
    else:
        total_busy = sum(c.busy_time for c in cores)
        utilization = total_busy / (len(cores) * total_time) if total_time > 0 else 0.0

    print("\n=== METRICS ===")
    print(f"Avg Waiting Time: {avg_wait:.2f}")
    print(f"Avg Turnaround Time: {avg_turnaround:.2f}")
    print(f"CPU Utilization: {utilization:.2f}")
    print(f"Deadline Miss: {miss}")