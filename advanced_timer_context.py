import time
import random
import string
import os
from contextlib import contextmanager

@contextmanager
def advanced_timer_context(prefix="timer_result", save_dir="./"):
    """高级上下文管理器，用于计时代码块执行时间并保存到指定目录的随机命名文件
    
    Args:
        prefix (str): 文件名前缀，默认为"timer_result"
        save_dir (str): 保存文件的目录，默认为当前目录"./"
    """
    # 确保保存目录存在
    os.makedirs(save_dir, exist_ok=True)
    
    # 记录开始时间
    start_time = time.time()
    
    # 生成随机文件名
    random_suffix = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    filename = f"{prefix}_{random_suffix}.txt"
    filepath = os.path.join(save_dir, filename)
    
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
        result_content += f"保存路径: {os.path.abspath(filepath)}\n"
        
        # 写入到指定目录的随机命名文件中
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(result_content)
        
        print(f"执行完成，结果已保存到文件: {filepath}")
        print(f"执行时间: {execution_time:.6f} 秒")

# 使用示例
if __name__ == "__main__":
    # 创建一个专门用于保存计时结果的目录
    os.makedirs("./timer_logs", exist_ok=True)
    
    # 示例1: 使用自定义前缀和保存目录
    with advanced_timer_context(prefix="calculation", save_dir="./timer_logs"):
        total = 0
        for i in range(500000):
            total += i
        print(f"计算结果: {total}")
    
    print("-" * 50)
    
    # 示例2: 使用默认参数
    with advanced_timer_context():
        time.sleep(1)
        print("睡眠1秒完成")