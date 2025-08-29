import time
import random
import string
import os
from contextlib import contextmanager

@contextmanager
def timer_context(prefix="execution_time", save_dir="./"):
    """上下文管理器，用于计时代码块执行时间，并将结果保存到随机命名文件
    
    Args:
        prefix (str): 文件名前缀，默认为"execution_time"
        save_dir (str): 保存文件的目录，默认为当前目录
    """
    # 确保保存目录存在
    os.makedirs(save_dir, exist_ok=True)
    
    # 记录开始时间
    start_time = time.time()
    
    # 生成随机文件名
    random_filename = prefix + "_" + ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + ".txt"
    filepath = os.path.join(save_dir, random_filename)
    
    try:
        # 执行代码块
        yield
    finally:
        # 记录结束时间
        end_time = time.time()
        execution_time = end_time - start_time
        
        # 将执行时间写入随机命名的文件
        with open(filepath, 'w') as f:
            f.write(f"代码块执行时间: {execution_time:.6f} 秒\n")
            f.write(f"开始时间: {time.ctime(start_time)}\n")
            f.write(f"结束时间: {time.ctime(end_time)}\n")
        
        print(f"执行时间已保存到文件: {filepath}")

# 示例用法
if __name__ == "__main__":
    # 使用上下文管理器计时一个代码块
    with timer_context():
        # 模拟一些工作
        time.sleep(2)
        total = sum(range(1000000))
        print(f"计算结果: {total}")