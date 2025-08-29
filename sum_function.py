import random
import string

def generate_random_filename():
    """生成一个随机的Python文件名"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_name}.py"

def sum_numbers_in_list(numbers):
    """
    对列表中的数字求和
    
    参数:
        numbers (list): 包含数字的列表
    
    返回:
        float/int: 列表中所有数字的和
    """
    return sum(numbers)

# 示例用法
if __name__ == "__main__":
    # 测试数据
    test_list = [1, 2, 3, 4, 5]
    result = sum_numbers_in_list(test_list)
    print(f"列表 {test_list} 的和为: {result}")
    
    # 测试包含浮点数的列表
    test_list_float = [1.5, 2.3, 3.7, 4.1, 5.9]
    result_float = sum_numbers_in_list(test_list_float)
    print(f"列表 {test_list_float} 的和为: {result_float}")