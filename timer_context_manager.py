import time
import random
import string
from contextlib import ContextDecorator

class Timer(ContextDecorator):
    """
    一个上下文管理器，用于计时代码块执行时间，并将结果保存到随机命名的文件中。
    """
    
    def __init__(self, prefix="execution_time"):
        """
        初始化Timer
        
        Args:
            prefix (str): 生成的文件名前缀
        """
        self.prefix = prefix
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
        
        # 生成随机文件名
        random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        filename = f"{self.prefix}_{random_suffix}.txt"
        
        # 将执行时间写入文件
        with open(filename, 'w') as f:
            f.write(f"Execution time: {self.execution_time:.6f} seconds\n")
            if exc_type:
                f.write(f"Exception occurred: {exc_type.__name__}: {exc_value}\n")
            else:
                f.write("No exceptions occurred\n")
        
        print(f"Execution time saved to {filename}")
        return False  # 不抑制异常

# 使用示例
if __name__ == "__main__":
    # 示例1: 作为上下文管理器使用
    with Timer("example1"):
        # 模拟一些工作
        time.sleep(1)
        print("Work completed in example 1")
    
    # 示例2: 作为装饰器使用
    @Timer("example2")
    def some_function():
        time.sleep(0.5)
        print("Function executed")
    
    some_function()