# Timer Context Manager

一个用于测量代码块执行时间并将结果保存到文件的Python上下文管理器。

## 功能

- 测量代码块的执行时间
- 将执行时间报告保存到文件
- 支持随机文件名和自定义文件名
- 记录开始和结束时间
- 捕获并记录异常信息
- 可自定义保存目录

## 安装和使用

直接将 `enhanced_timer.py` 文件复制到您的项目中即可使用。

## 使用示例

### 1. 基本用法（随机文件名）

```python
from enhanced_timer import Timer
import time

with Timer("my_task", "./reports"):
    # 您的代码
    time.sleep(1)
    print("Task completed")
```

这将创建一个类似 `./reports/my_task_a1b2c3d4.txt` 的文件。

### 2. 使用自定义文件名

```python
from enhanced_timer import Timer
import time

with Timer(save_file="custom_report.txt", save_dir="./reports"):
    # 您的代码
    time.sleep(0.5)
    print("Task completed")
```

这将创建 `./reports/custom_report.txt` 文件。

### 3. 作为装饰器使用

```python
from enhanced_timer import Timer
import time

@Timer("function_timer", "./reports")
def my_function():
    time.sleep(0.5)
    return "Function result"

result = my_function()
```

## 生成的报告内容

报告文件包含以下信息：
- 执行时间报告标题
- 开始和结束时间（人类可读格式）
- 执行时间（秒）
- 异常信息（如果发生异常）
- 进程ID

## 参数说明

- `prefix`: 生成文件名的前缀（默认："execution_time"）
- `save_dir`: 报告文件保存目录（默认："./"）
- `save_file`: 指定的文件名（可选）

## 许可证

MIT