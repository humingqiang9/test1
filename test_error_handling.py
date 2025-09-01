import time
from timer_context_manager import Timer

# 测试异常情况
try:
    with Timer(prefix="error_test_", suffix=".log") as timer:
        time.sleep(0.5)
        print("在执行过程中引发异常...")
        raise ValueError("这是一个测试异常")
except ValueError as e:
    print(f"捕获到异常: {e}")

print(f"代码块执行耗时: {timer.elapsed_time:.6f} 秒")