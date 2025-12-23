import pandas as pd

def fcfs(processes):
    processes = sorted(processes, key=lambda x: x['arrival_time'])
    time = 0
    result = []
    for p in processes:
        start_time = max(time, p['arrival_time'])
        finish_time = start_time + p['burst_time']
        time = finish_time
        result.append({
            'Process': p['name'],
            'Arrival': p['arrival_time'],
            'Burst': p['burst_time'],
            'Start': start_time,
            'Finish': finish_time,
            'Turnaround': finish_time - p['arrival_time'],
            'Waiting': start_time - p['arrival_time']
        })
    return pd.DataFrame(result)

def sjf(processes):
    processes = sorted(processes, key=lambda x: (x['arrival_time'], x['burst_time']))
    time = 0
    result = []
    for p in processes:
        start_time = max(time, p['arrival_time'])
        finish_time = start_time + p['burst_time']
        time = finish_time
        result.append({
            'Process': p['name'],
            'Arrival': p['arrival_time'],
            'Burst': p['burst_time'],
            'Start': start_time,
            'Finish': finish_time,
            'Turnaround': finish_time - p['arrival_time'],
            'Waiting': start_time - p['arrival_time']
        })
    return pd.DataFrame(result)

def priority_scheduling(processes):
    processes = sorted(processes, key=lambda x: (x['priority'], x['arrival_time']))
    time = 0
    result = []
    for p in processes:
        start_time = max(time, p['arrival_time'])
        finish_time = start_time + p['burst_time']
        time = finish_time
        result.append({
            'Process': p['name'],
            'Arrival': p['arrival_time'],
            'Burst': p['burst_time'],
            'Priority': p['priority'],
            'Start': start_time,
            'Finish': finish_time,
            'Turnaround': finish_time - p['arrival_time'],
            'Waiting': start_time - p['arrival_time']
        })
    return pd.DataFrame(result)
