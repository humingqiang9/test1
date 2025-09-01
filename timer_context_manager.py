import time
import random
import string
from contextlib import ContextDecorator

class Timer(ContextDecorator):
    """
    一个上下文管理器，用于计时代码块的执行时间，
    并将结果保存到随机命名的文件中。
    """
    
    def __init__(self, filename_prefix="execution_time"):
        """
        初始化计时器
        
        :param filename_prefix: 生成的文件名前缀
        """
        self.filename_prefix = filename_prefix
        self.start_time = None
        self.end_time = None
        self.execution_time = None
    
    def __enter__(self):
        """进入上下文时记录开始时间"""
        self.start_time = time.perf_counter()
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        """退出上下文时计算执行时间并保存到文件"""
        self.end_time = time.perf_counter()
        self.execution_time = self.end_time - self.start_time
        
        # 生成随机文件名
        random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        filename = f"{self.filename_prefix}_{random_suffix}.txt"
        
        # 将执行时间写入文件
        with open(filename, 'w') as f:
            f.write(f"代码块执行时间: {self.execution_time:.6f} 秒\n")
            f.write(f"开始时间: {self.start_time}\n")
            f.write(f"结束时间: {self.end_time}\n")
            
            # 如果有异常发生，也记录异常信息
            if exc_type:
                f.write(f"异常类型: {exc_type.__name__}\n")
                f.write(f"异常值: {exc_value}\n")
        
        print(f"执行时间已保存到文件: {filename}")
        return False  # 不抑制异常

# 使用示例
if __name__ == "__main__":
    # 示例1: 作为上下文管理器使用
    with Timer():
        # 模拟一些工作
        time.sleep(1)
        sum(range(1000000))
    
    # 示例2: 作为装饰器使用
    @Timer()
    def example_function():
        time.sleep(0.5)
        return sum(range(500000))
    
    result = example_function()
    print(f"函数返回值: {result}")