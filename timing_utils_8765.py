import time
import functools

def timing_decorator(func):
    """
    装饰器：打印函数执行时间
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"函数 '{func.__name__}' 执行时间: {execution_time:.4f} 秒")
        return result
    return wrapper

# 示例用法
if __name__ == "__main__":
    @timing_decorator
    def example_function():
        """示例函数，休眠2秒"""
        time.sleep(2)
        return "任务完成"
    
    # 调用被装饰的函数
    result = example_function()
    print(result)