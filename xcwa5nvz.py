
def sum_numbers_in_list(numbers):
    """
    计算列表中所有数字的和
    
    参数:
    numbers (list): 包含数字的列表
    
    返回:
    float/int: 列表中所有数字的和
    """
    return sum(numbers)

# 示例使用
if __name__ == "__main__":
    test_list = [1, 2, 3, 4, 5]
    result = sum_numbers_in_list(test_list)
    print(f"列表 {test_list} 中数字的和为: {result}")
