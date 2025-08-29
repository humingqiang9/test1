# Timer Context Manager

这是一个Python上下文管理器，用于测量代码块的执行时间，并将结果保存到随机命名的文件中。

## 功能

- 测量代码块执行时间
- 自动生成随机文件名保存结果
- 支持自定义文件名前缀
- 支持指定保存目录
- 即使代码块中发生异常，也会记录执行时间

## 使用方法

### 基本用法

```python
from timer_context import timer_context

with timer_context():
    # 你的代码
    time.sleep(2)
    print("执行一些操作")
```

### 自定义前缀

```python
with timer_context(prefix="my_custom_prefix"):
    # 你的代码
    result = sum(range(1000000))
```

### 指定保存目录

```python
with timer_context(prefix="experiment", save_dir="./results"):
    # 你的代码
    process_data()
```

## 输出文件格式

生成的文件包含以下信息：
- 代码块执行时间（秒）
- 开始时间
- 结束时间

示例：
```
代码块执行时间: 2.001234 秒
开始时间: Fri Aug 29 10:30:45 2025
结束时间: Fri Aug 29 10:30:47 2025
```