import time
from timer_context import timer_context

def example_function():
    """示例函数，用于测试计时器"""
    time.sleep(1)
    return sum(i**2 for i in range(100000))

def another_example():
    """另一个示例函数"""
    time.sleep(0.5)
    return [i for i in range(10000) if i % 2 == 0]

if __name__ == "__main__":
    # 测试第一个函数
    with timer_context():
        result1 = example_function()
        print(f"第一个函数结果: {result1}")
    
    print("-" * 40)
    
    # 测试第二个函数，使用自定义前缀
    with timer_context(prefix="math_operation"):
        result2 = another_example()
        print(f"第二个函数结果: {len(result2)} 个偶数")
    
    print("-" * 40)
    
    # 测试保存到特定目录
    with timer_context(prefix="test_run", save_dir="./timing_results"):
        print("执行一些测试...")
        time.sleep(0.5)
        print("测试完成")
    
    print("-" * 40)
    
    # 测试一个包含异常的代码块
    try:
        with timer_context(prefix="error_test"):
            print("开始执行可能出错的代码...")
            time.sleep(0.5)
            raise ValueError("这是一个测试异常")
    except ValueError as e:
        print(f"捕获到异常: {e}")
        print("但计时器仍然记录了执行时间")