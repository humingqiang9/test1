import time
import random
from timer_context_manager import Timer

def bubble_sort(arr):
    """冒泡排序算法"""
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def quick_sort(arr):
    """快速排序算法"""
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# 测试不同算法的性能
if __name__ == "__main__":
    # 生成测试数据
    data = [random.randint(1, 1000) for _ in range(1000)]
    
    # 使用计时器测试冒泡排序
    with Timer("bubble_sort_timing"):
        sorted_data_bubble = bubble_sort(data.copy())
    
    # 使用计时器测试快速排序
    with Timer("quick_sort_timing"):
        sorted_data_quick = quick_sort(data.copy())
    
    print("性能测试完成！")