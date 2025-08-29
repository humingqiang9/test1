import threading
import time

def print_thread_name():
    """Function to print the current thread's name"""
    thread_name = threading.current_thread().name
    print(f"Hello from thread: {thread_name}")

def main():
    # Create and start 5 threads
    threads = []
    for i in range(5):
        # Create a thread with a custom name
        thread = threading.Thread(target=print_thread_name, name=f"Thread-{i+1}")
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    print("All threads have finished.")

if __name__ == "__main__":
    main()