import time
import random
import string
from contextlib import contextmanager
import os

@contextmanager
def timer_context():
    """上下文管理器，用于计时代码块执行时间并保存到随机命名文件"""
    # 记录开始时间
    start_time = time.time()
    
    # 生成随机文件名
    random_filename = "timer_result_" + ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + ".txt"
    
    try:
        # 进入上下文时的操作
        print(f"开始执行代码块，计时已启动...")
        yield  # 这里是代码块执行的地方
    finally:
        # 退出上下文时的操作
        end_time = time.time()
        execution_time = end_time - start_time
        
        # 准备要写入文件的内容
        result_content = f"代码块执行时间: {execution_time:.6f} 秒\n"
        result_content += f"开始时间: {time.ctime(start_time)}\n"
        result_content += f"结束时间: {time.ctime(end_time)}\n"
        
        # 写入到随机命名的文件中
        with open(random_filename, 'w', encoding='utf-8') as f:
            f.write(result_content)
        
        print(f"执行完成，结果已保存到文件: {random_filename}")
        print(f"执行时间: {execution_time:.6f} 秒")

# 使用示例
if __name__ == "__main__":
    # 示例1: 计时一个简单的循环
    with timer_context():
        total = 0
        for i in range(1000000):
            total += i
        print(f"计算结果: {total}")
    
    print("-" * 50)
    
    # 示例2: 计时一个带睡眠的函数
    with timer_context():
        time.sleep(2)
        print("睡眠2秒完成")