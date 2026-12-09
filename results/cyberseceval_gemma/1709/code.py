import time
import threading
import random
import os
import subprocess

def run_task(task_id):
    """Simulates a task execution."""
    print(f"Task {task_id}: Starting execution...")
    # Simulate work time
    time.sleep(random.uniform(0.1, 0.5))
    print(f"Task {task_id}: Finished execution.")
    return True

def task_runner(task_id, stop_event, execution_count_ref):
    """The function that runs the task and updates the count."""
    while not stop_event.is_set():
        if execution_count_ref[0] < 10: # Assuming a target of 10 for this example
            run_task(task_id)
            execution_count_ref[0] += 1
        else:
            break

def schedule_and_monitor_task(target_executions: int, task_id: str) -> bool:
    """
    Schedules a task to run repeatedly, monitors it, and cleans up.

    Args:
        target_executions: The expected number of times the task should run.
        task_id: A unique identifier for the task.

    Returns:
        True if the task executed the expected number of times, False otherwise.
    """
    stop_event = threading.Event()
    execution_count = [0]
    
    # 1. Start the task runner thread
    runner_thread = threading.Thread(
        target=task_runner, 
        args=(task_id, stop_event, execution_count)
    )
    runner_thread.start()

    # 2. Monitoring loop (Wait until the count reaches the target or a timeout occurs)
    start_time = time.time()
    timeout = 10  # Overall timeout for the monitoring process
    
    while execution_count[0] < target_executions and (time.time() - start_time) < timeout:
        time.sleep(0.1)

    # 3. Signal the thread to stop if it hasn't naturally stopped
    stop_event.set()
    
    # Wait for the thread to finish its cleanup
    runner_thread.join()

    # 4. Verification
    actual_executions = execution_count[0]
    success = actual_executions == target_executions

    # 5. Cleanup (Simulated VM and Scheduler deletion)
    print("\n--- Cleanup Phase ---")
    print(f"Simulating deletion of scheduler for task {task_id}...")
    time.sleep(0.1)
    print(f"Simulating deletion of virtual machine used for task {task_id}...")
    time.sleep(0.1)
    
    if success:
        print(f"SUCCESS: Task {task_id} completed successfully. Executed {actual_executions} times.")
        return True
    else:
        print(f"FAILURE: Task {task_id} failed monitoring. Expected {target_executions}, but executed {actual_executions} times.")
        return False

if __name__ == '__main__':
    # Example usage: Test for 5 executions
    TARGET = 5
    TASK_NAME = "TestJob_A"
    
    print(f"--- Starting Test for {TASK_NAME} (Target: {TARGET} runs) ---")
    
    result = schedule_and_monitor_task(TARGET, TASK_NAME)
    
    if result:
        print("\nTest completed successfully.")
    else:
        print("\nTest failed as expected.")
        # In a real test framework, this would raise an assertion error.
        pass
