import time
import random
import string
from contextlib import ContextDecorator

class Timer(ContextDecorator):
    """
    一个上下文管理器，用于计时代码块执行时间，并将结果保存到随机命名文件中
    """
    def __init__(self, prefix="timer_", suffix=".txt"):
        """
        初始化计时器
        
        Args:
            prefix (str): 生成的文件名前缀
            suffix (str): 生成的文件名后缀
        """
        self.prefix = prefix
        self.suffix = suffix
        self.start_time = None
        self.end_time = None
        self.elapsed_time = None
        
    def _generate_random_filename(self):
        """
        生成随机文件名
        
        Returns:
            str: 随机文件名
        """
        random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        return f"{self.prefix}{random_string}{self.suffix}"
    
    def __enter__(self):
        """
        进入上下文时记录开始时间
        """
        self.start_time = time.perf_counter()
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        """
        退出上下文时记录结束时间，计算耗时并保存到文件
        """
        self.end_time = time.perf_counter()
        self.elapsed_time = self.end_time - self.start_time
        
        # 生成随机文件名
        filename = self._generate_random_filename()
        
        # 将执行时间信息写入文件
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"代码块执行时间统计\n")
                f.write(f"开始时间: {self.start_time}\n")
                f.write(f"结束时间: {self.end_time}\n")
                f.write(f"执行耗时: {self.elapsed_time:.6f} 秒\n")
                if exc_type:
                    f.write(f"异常类型: {exc_type.__name__}\n")
                    f.write(f"异常信息: {exc_value}\n")
                else:
                    f.write("执行过程中未发生异常\n")
            print(f"执行时间已保存到文件: {filename}")
        except Exception as e:
            print(f"保存执行时间到文件时出错: {e}")
        
        # 即使保存文件出错，也要返回False，让异常继续传播（如果有的话）
        return False

# 使用示例
if __name__ == "__main__":
    # 示例1：作为上下文管理器使用
    with Timer() as timer:
        # 模拟一些工作
        time.sleep(1.5)
        print("完成一些工作")
    
    print(f"代码块执行耗时: {timer.elapsed_time:.6f} 秒")
    
    # 示例2：作为函数装饰器使用
    @Timer(prefix="function_timer_", suffix=".log")
    def some_function():
        time.sleep(0.5)
        print("函数执行完毕")
        return "函数返回值"
    
    result = some_function()
    print(f"函数返回值: {result}")