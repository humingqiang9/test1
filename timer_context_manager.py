import time
import random
import string
from contextlib import ContextDecorator

class TimerContextManager(ContextDecorator):
    """
    一个上下文管理器，用于计时代码块执行时间，并将结果保存到随机命名的文件中。
    """
    
    def __init__(self, prefix="execution_time"):
        """
        初始化计时器
        
        Args:
            prefix (str): 生成的文件名前缀
        """
        self.prefix = prefix
        self.start_time = None
        self.end_time = None
        self.execution_time = None
    
    def __enter__(self):
        """
        进入上下文时记录开始时间
        """
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        """
        退出上下文时记录结束时间，计算执行时间，并保存到文件
        
        Args:
            exc_type: 异常类型
            exc_value: 异常值
            traceback: 异常 traceback 对象
            
        Returns:
            bool: False表示不抑制异常
        """
        self.end_time = time.time()
        self.execution_time = self.end_time - self.start_time
        
        # 生成随机文件名
        random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        filename = f"{self.prefix}_{random_suffix}.txt"
        
        # 将执行时间写入文件
        with open(filename, 'w') as f:
            f.write(f"代码块执行时间: {self.execution_time:.6f} 秒\n")
            f.write(f"开始时间: {self.start_time:.6f}\n")
            f.write(f"结束时间: {self.end_time:.6f}\n")
            if exc_type:
                f.write(f"发生异常: {exc_type.__name__}: {exc_value}\n")
            else:
                f.write("执行成功，无异常\n")
        
        print(f"执行时间已保存到文件: {filename}")
        print(f"代码块执行时间: {self.execution_time:.6f} 秒")
        
        # 返回 False 表示不抑制异常，让异常正常传播
        return False

# 使用示例
if __name__ == "__main__":
    # 示例1: 使用 with 语句
    with TimerContextManager("sample_task") as timer:
        # 模拟一些工作
        time.sleep(1)
        print("执行一些任务...")
    
    # 示例2: 作为函数装饰器使用
    @TimerContextManager("decorated_function")
    def sample_function():
        time.sleep(0.5)
        print("在装饰函数中执行任务...")
        return "任务完成"
    
    result = sample_function()
    print(result)