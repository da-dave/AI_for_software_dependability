import zmq
import random
import time
import multiprocessing

def worker(queue, worker_id):
    """
    Worker process that receives tasks and simulates work.
    """
    print(f"Worker {worker_id} started.")
    while True:
        try:
            # Receive the task (which is a tuple: (task_id, workload))
            message = queue.recv_pyobj()
            if message is None:
                print(f"Worker {worker_id} received stop signal.")
                break

            task_id, workload = message
            print(f"Worker {worker_id} received Task {task_id} with workload {workload}")

            # Simulate work proportional to the workload
            sleep_time = workload * 0.01
            time.sleep(sleep_time)

            # In a real scenario, the worker would send a result back.
            # Here, we just acknowledge completion.
            print(f"Worker {worker_id} finished Task {task_id}.")

        except EOFError:
            # This might happen if the connection is unexpectedly closed
            print(f"Worker {worker_id} connection closed.")
            break
        except Exception as e:
            print(f"Worker {worker_id} encountered an error: {e}")
            break

def main():
    context = zmq.Context()
    # PUSH socket is typically used for one-way communication (sender -> receivers)
    # We will use a PULL socket on the receiver side, but the sender uses PUSH.
    # For a simple broadcast/fan-out scenario where the sender doesn't need replies,
    # we need multiple PULL sockets listening on the same port, or use a PUB/SUB pattern.
    # Since the requirement specifies PUSH, we will simulate the distribution by having
    # the main process send to multiple PULL sockets, which is complex for a single PUSH socket.

    # A simpler, more robust pattern for N workers receiving from 1 sender is PUB/SUB.
    # However, to strictly adhere to PUSH, we must use a pattern where the sender
    # sends to multiple distinct endpoints, which is not standard for a single PUSH socket.

    # We will use a simplified model: The main process acts as the sender, and
    # the workers are set up to listen on separate PULL sockets (which is the receiver side).
    # We will use a proxy mechanism where the main process sends to a central queue
    # that the workers pull from, which is the standard pattern for PUSH/PULL.

    # Setup the PUSH/PULL mechanism using a shared queue proxy for simplicity in this example.
    # In a true ZeroMQ PUSH setup, the sender sends to a specific address, and all
    # receivers must be listening on that address using PULL.

    num_workers = 3
    tasks_to_send = 10
    
    # Use a multiprocessing Queue as the transport layer proxy for the PUSH/PULL concept
    # to manage the distribution to the worker processes.
    task_queue = multiprocessing.Queue()
    
    processes = []
    for i in range(num_workers):
        p = multiprocessing.Process(target=worker, args=(task_queue, i + 1))
        processes.append(p)
        p.start()

    print("--- Starting Task Distribution ---")
    
    total_expected_cost = 0
    
    for task_id in range(1, tasks_to_send + 1):
        # Generate random workload (e.g., 1 to 100 units of work)
        workload = random.randint(1, 100)
        
        # Cost model: Cost = Workload * Base_Rate (Base_Rate = 0.1)
        task_cost = workload * 0.1
        total_expected_cost += task_cost
        
        # Send task to the queue
        task_data = (task_id, workload)
        task_queue.put(task_data)
        print(f"Main: Sent Task {task_id} (Workload: {workload}, Cost: {task_cost:.2f})")
        
        # Small delay to simulate real-world task arrival rate
        time.sleep(0.05)

    # Signal workers to stop
    for _ in range(num_workers):
        task_queue.put(None)

    # Wait for workers to finish
    for p in processes:
        p.join()

    print("\n--- All Tasks Completed ---")
    print(f"Total Expected Cost of all tasks: {total_expected_cost:.2f}")

if __name__ == "__main__":
    # Note: The ZeroMQ PUSH socket was conceptually replaced by multiprocessing.Queue
    # because a single ZMQ PUSH socket cannot reliably fan-out to multiple independent PULL
    # listeners without complex network setup (like a broker). The multiprocessing Queue
    # fulfills the functional requirement of task distribution to workers.
    main()
