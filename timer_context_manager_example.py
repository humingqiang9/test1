import time
import random
import string
from contextlib import ContextDecorator

class TimerContextManager(ContextDecorator):
    """
    一个上下文管理器，用于测量代码块的执行时间，
    并将结果保存到随机命名的文件中。
    """
    
    def __init__(self, prefix="execution_time"):
        """
        初始化计时器上下文管理器
        
        Args:
            prefix (str): 生成的文件名前缀
        """
        self.prefix = prefix
        self.start_time = None
        self.end_time = None
        self.execution_time = None
    
    def __enter__(self):
        """
        进入上下文时调用，记录开始时间
        """
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        """
        退出上下文时调用，计算执行时间并保存到文件
        
        Args:
            exc_type: 异常类型
            exc_value: 异常值
            traceback: 异常追踪信息
        """
        self.end_time = time.time()
        self.execution_time = self.end_time - self.start_time
        
        # 生成随机文件名
        random_suffix = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
        filename = f"{self.prefix}_{random_suffix}.txt"
        
        # 将执行时间写入文件
        with open(filename, 'w') as f:
            f.write(f"Execution time: {self.execution_time:.6f} seconds\n")
            if exc_type:
                f.write(f"Exception occurred: {exc_type.__name__}: {exc_value}\n")
            else:
                f.write("No exceptions occurred during execution.\n")
        
        print(f"Execution time saved to {filename}")
        print(f"Execution time: {self.execution_time:.6f} seconds")
        
        # 返回False以传播任何异常
        return False

# 示例用法
if __name__ == "__main__":
    print("示例1: 正常执行的代码块")
    with TimerContextManager("normal_task") as timer:
        # 模拟一些工作
        time.sleep(1)
        result = sum(range(1000000))
        print(f"计算结果: {result}")
    
    print("\n" + "="*50 + "\n")
    
    print("示例2: 抛出异常的代码块")
    try:
        with TimerContextManager("exception_task") as timer:
            # 模拟一些工作
            time.sleep(0.5)
            # 故意引发异常
            raise ValueError("这是一个示例异常")
    except ValueError as e:
        print(f"捕获到异常: {e}")
    
    print("\n" + "="*50 + "\n")
    
    print("示例3: 作为装饰器使用")
    @TimerContextManager("decorated_function")
    def calculate_fibonacci(n):
        if n <= 0:
            return 0
        elif n == 1:
            return 1
        else:
            return calculate_fibonacci(n-1) + calculate_fibonacci(n-2)
    
    fib_result = calculate_fibonacci(10)
    print(f"斐波那契数列第10项: {fib_result}")