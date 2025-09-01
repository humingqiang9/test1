import time
import random
import string
from contextlib import contextmanager
import os

@contextmanager
def timer_context():
    """
    上下文管理器，用于计时代码块的执行时间，并将结果保存到随机命名的文件中。
    """
    # 记录开始时间
    start_time = time.time()
    
    # 生成随机文件名
    random_filename = "timer_result_" + ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + ".txt"
    
    try:
        # 执行代码块
        yield
    finally:
        # 记录结束时间并计算执行时间
        end_time = time.time()
        execution_time = end_time - start_time
        
        # 将执行时间保存到文件
        with open(random_filename, 'w') as f:
            f.write(f"Execution time: {execution_time:.6f} seconds\n")
            f.write(f"Start time: {start_time:.6f}\n")
            f.write(f"End time: {end_time:.6f}\n")
        
        print(f"Execution time saved to {random_filename}")

# 示例用法
if __name__ == "__main__":
    # 示例1：计时一个简单的循环
    with timer_context():
        total = 0
        for i in range(1000000):
            total += i
        print(f"Total: {total}")
    
    # 示例2：计时一个带异常的代码块
    try:
        with timer_context():
            time.sleep(1)
            raise ValueError("这是一个示例异常")
    except ValueError as e:
        print(f"捕获到异常: {e}")