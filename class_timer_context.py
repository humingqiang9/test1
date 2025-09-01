import time
import random
import string

class TimerContext:
    """
    一个计时上下文管理器类，用于测量代码块的执行时间并将结果保存到文件。
    """
    
    def __init__(self, filename_prefix="timer_result", time_unit="seconds", save_to_file=True):
        """
        初始化计时器上下文管理器。
        
        参数:
        filename_prefix (str): 生成文件名的前缀
        time_unit (str): 时间单位，可选 "seconds", "milliseconds", "microseconds"
        save_to_file (bool): 是否将结果保存到文件
        """
        self.filename_prefix = filename_prefix
        self.time_unit = time_unit
        self.save_to_file = save_to_file
        self.start_time = None
        self.end_time = None
        self.execution_time = None
        self.filename = None
    
    def __enter__(self):
        """进入上下文时记录开始时间"""
        self.start_time = time.time()
        # 生成随机文件名（如果需要保存到文件）
        if self.save_to_file:
            self.filename = self.filename_prefix + "_" + ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + ".txt"
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        """退出上下文时计算执行时间并保存结果"""
        self.end_time = time.time()
        self.execution_time = self.end_time - self.start_time
        
        # 根据指定的时间单位转换执行时间
        display_time = self.execution_time
        unit_str = "seconds"
        if self.time_unit == "milliseconds":
            display_time *= 1000
            unit_str = "milliseconds"
        elif self.time_unit == "microseconds":
            display_time *= 1000000
            unit_str = "microseconds"
        
        # 准备输出信息
        result_info = f"Execution time: {display_time:.6f} {unit_str}\n"
        result_info += f"Start time: {self.start_time:.6f} seconds (UNIX timestamp)\n"
        result_info += f"End time: {self.end_time:.6f} seconds (UNIX timestamp)\n"
        result_info += f"Time unit: {self.time_unit}\n"
        
        # 如果有异常，也记录异常信息
        if exc_type:
            result_info += f"Exception type: {exc_type.__name__}\n"
            result_info += f"Exception value: {exc_value}\n"
        
        # 保存到文件或打印到控制台
        if self.save_to_file and self.filename:
            with open(self.filename, 'w') as f:
                f.write(result_info)
            print(f"Execution time saved to {self.filename}")
        else:
            print(result_info)
        
        # 返回False以传播任何异常
        return False

# 示例用法
if __name__ == "__main__":
    # 示例1：基本用法
    with TimerContext() as timer:
        total = 0
        for i in range(100000):
            total += i
        print(f"Total: {total}")
    print(f"从上下文管理器获取的执行时间: {timer.execution_time:.6f} seconds\n")
    
    # 示例2：自定义前缀和时间单位
    with TimerContext(filename_prefix="class_timer", time_unit="milliseconds") as timer:
        time.sleep(0.1)
        print("Slept for 0.1 seconds")
    
    # 示例3：仅打印结果，不保存到文件
    with TimerContext(save_to_file=False) as timer:
        # 一些计算操作
        result = sum([i**2 for i in range(50000)])
        print(f"Sum of squares: {result}")
    
    # 示例4：处理异常情况
    try:
        with TimerContext(filename_prefix="exception_timer") as timer:
            raise ValueError("这是一个测试异常")
    except ValueError as e:
        print(f"捕获到异常: {e}")