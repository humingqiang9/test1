import time
import random
import string

class TimerContext:
    """使用类实现的上下文管理器，用于计时代码块执行时间并保存到随机命名文件"""
    
    def __init__(self):
        self.start_time = None
        self.end_time = None
        self.execution_time = None
        self.filename = None
    
    def __enter__(self):
        """进入上下文时的操作"""
        self.start_time = time.time()
        # 生成随机文件名
        self.filename = "class_timer_result_" + ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + ".txt"
        print(f"开始执行代码块，计时已启动...")
        return self  # 返回实例对象，可以在with语句中使用
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出上下文时的操作"""
        self.end_time = time.time()
        self.execution_time = self.end_time - self.start_time
        
        # 准备要写入文件的内容
        result_content = f"代码块执行时间: {self.execution_time:.6f} 秒\n"
        result_content += f"开始时间: {time.ctime(self.start_time)}\n"
        result_content += f"结束时间: {time.ctime(self.end_time)}\n"
        
        # 如果有异常发生，也记录异常信息
        if exc_type:
            result_content += f"发生异常: {exc_type.__name__}: {exc_val}\n"
        
        # 写入到随机命名的文件中
        with open(self.filename, 'w', encoding='utf-8') as f:
            f.write(result_content)
        
        print(f"执行完成，结果已保存到文件: {self.filename}")
        print(f"执行时间: {self.execution_time:.6f} 秒")
        
        # 返回None或False表示不抑制异常
        return False

# 使用示例
if __name__ == "__main__":
    # 示例1: 计时一个简单的循环
    with TimerContext() as timer:
        total = 0
        for i in range(1000000):
            total += i
        print(f"计算结果: {total}")
    
    print("-" * 50)
    
    # 示例2: 计时一个带睡眠的函数
    with TimerContext() as timer:
        time.sleep(1.5)
        print("睡眠1.5秒完成")
    
    print("-" * 50)
    
    # 示例3: 处理异常情况
    try:
        with TimerContext() as timer:
            raise ValueError("这是一个测试异常")
    except ValueError as e:
        print(f"捕获到异常: {e}")