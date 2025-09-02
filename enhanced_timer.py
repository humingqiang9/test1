import time
import random
import string
import os
from contextlib import ContextDecorator

class Timer(ContextDecorator):
    """
    一个增强的上下文管理器，用于计时代码块执行时间，并将结果保存到随机命名或指定的文件中。
    """
    
    def __init__(self, prefix="execution_time", save_dir="./", save_file=None):
        """
        初始化Timer
        
        Args:
            prefix (str): 生成的文件名前缀（当save_file为None时使用）
            save_dir (str): 保存文件的目录
            save_file (str): 指定的文件名（可选）
        """
        self.prefix = prefix
        self.save_dir = save_dir
        self.save_file = save_file
        self.start_time = None
        self.end_time = None
        self.execution_time = None
    
    def __enter__(self):
        """进入上下文时记录开始时间"""
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        """退出上下文时记录结束时间，并保存执行时间到文件"""
        self.end_time = time.time()
        self.execution_time = self.end_time - self.start_time
        
        # 确保目录存在
        os.makedirs(self.save_dir, exist_ok=True)
        
        # 确定文件名
        if self.save_file:
            filepath = os.path.join(self.save_dir, self.save_file)
        else:
            # 生成随机文件名
            random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
            filename = f"{self.prefix}_{random_suffix}.txt"
            filepath = os.path.join(self.save_dir, filename)
        
        # 将执行时间和其他信息写入文件
        with open(filepath, 'w') as f:
            f.write(f"Execution Timer Report\n")
            f.write(f"=====================\n")
            f.write(f"Start time: {time.ctime(self.start_time)}\n")
            f.write(f"End time: {time.ctime(self.end_time)}\n")
            f.write(f"Execution time: {self.execution_time:.6f} seconds\n")
            
            if exc_type:
                f.write(f"Exception occurred: {exc_type.__name__}: {exc_value}\n")
            else:
                f.write("No exceptions occurred\n")
            
            # 添加系统信息
            f.write(f"Process ID: {os.getpid()}\n")
        
        print(f"Execution time report saved to {filepath}")
        return False  # 不抑制异常

# 使用示例
if __name__ == "__main__":
    # 示例1: 使用随机文件名
    with Timer("test_run", "./reports"):
        # 模拟一些工作
        time.sleep(0.1)
        print("Random filename example completed")
    
    # 示例2: 使用指定文件名
    with Timer(save_file="my_custom_report.txt", save_dir="./reports"):
        time.sleep(0.2)
        print("Custom filename example completed")
    
    # 示例3: 测试异常情况
    try:
        with Timer("exception_test", "./reports"):
            time.sleep(0.05)
            raise ValueError("This is a test exception")
    except ValueError:
        print("Exception was caught as expected")