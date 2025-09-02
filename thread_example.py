import threading
import time
import random

def worker(thread_number):
    """工作线程函数，打印线程名和执行信息"""
    # 获取当前线程对象
    current_thread = threading.current_thread()
    
    # 打印线程名和线程编号
    print(f"线程名: {current_thread.name}, 线程编号: {thread_number} - 开始执行")
    
    # 模拟一些工作，随机休眠0-2秒
    sleep_time = random.uniform(0, 2)
    time.sleep(sleep_time)
    
    print(f"线程名: {current_thread.name}, 线程编号: {thread_number} - 执行完毕")

def main():
    """主函数，创建并启动多个线程"""
    threads = []
    
    # 创建5个线程
    for i in range(5):
        # 创建线程，传入工作函数和参数
        thread = threading.Thread(target=worker, args=(i,), name=f"Worker-Thread-{i}")
        threads.append(thread)
        thread.start()  # 启动线程
    
    # 等待所有线程完成
    for thread in threads:
        thread.join()
    
    print("所有线程执行完毕")

if __name__ == "__main__":
    main()