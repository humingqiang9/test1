import time
import random
import string
from contextlib import contextmanager
import os

@contextmanager
def timer_context(filename_prefix="timer_result", time_unit="seconds"):
    """
    上下文管理器，用于计时代码块的执行时间，并将结果保存到随机命名的文件中。
    
    参数:
    filename_prefix (str): 生成文件名的前缀
    time_unit (str): 时间单位，可选 "seconds", "milliseconds", "microseconds"
    """
    # 记录开始时间
    start_time = time.time()
    
    # 生成随机文件名
    random_filename = filename_prefix + "_" + ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + ".txt"
    
    try:
        # 执行代码块
        yield
    finally:
        # 记录结束时间并计算执行时间
        end_time = time.time()
        execution_time = end_time - start_time
        
        # 根据指定的时间单位转换执行时间
        if time_unit == "milliseconds":
            execution_time *= 1000
            unit_str = "milliseconds"
        elif time_unit == "microseconds":
            execution_time *= 1000000
            unit_str = "microseconds"
        else:
            unit_str = "seconds"
        
        # 将执行时间保存到文件
        with open(random_filename, 'w') as f:
            f.write(f"Execution time: {execution_time:.6f} {unit_str}\n")
            f.write(f"Start time: {start_time:.6f} seconds (UNIX timestamp)\n")
            f.write(f"End time: {end_time:.6f} seconds (UNIX timestamp)\n")
            f.write(f"Time unit: {time_unit}\n")
        
        print(f"Execution time saved to {random_filename}")

# 示例用法
if __name__ == "__main__":
    # 示例1：使用默认参数
    with timer_context():
        total = 0
        for i in range(100000):
            total += i
        print(f"Total: {total}")
    
    # 示例2：自定义文件名前缀
    with timer_context(filename_prefix="my_custom_timer"):
        time.sleep(0.5)
        print("Slept for 0.5 seconds")
    
    # 示例3：使用毫秒作为时间单位
    with timer_context(filename_prefix="millisecond_timer", time_unit="milliseconds"):
        # 一些计算操作
        result = sum([i**2 for i in range(10000)])
        print(f"Sum of squares: {result}")