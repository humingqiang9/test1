from timing_decorator import timing_decorator
import time

@timing_decorator
def example_function():
    """示例函数，模拟一些耗时操作"""
    time.sleep(1)
    return "任务完成"

if __name__ == "__main__":
    result = example_function()
    print(result)