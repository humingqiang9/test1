import time
from timer_context_manager import Timer

# 测试异常情况下的计时器
if __name__ == "__main__":
    try:
        with Timer("exception_timing"):
            time.sleep(0.1)
            # 故意引发异常
            raise ValueError("这是一个测试异常")
    except ValueError as e:
        print(f"捕获到异常: {e}")
    
    print("程序继续执行...")