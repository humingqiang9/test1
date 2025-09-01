import random
import string

def sum_numbers_in_list(numbers):
    """
    计算列表中所有数字的和
    
    参数:
    numbers (list): 包含数字的列表
    
    返回:
    float/int: 列表中所有数字的和
    """
    total = 0
    for num in numbers:
        total += num
    return total

def generate_random_filename():
    """
    生成一个随机的Python文件名
    
    返回:
    str: 随机生成的文件名（以.py结尾）
    """
    # 生成一个随机的字母数字字符串
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_string}.py"

# 示例使用
if __name__ == "__main__":
    # 测试数据
    test_list = [1, 2, 3, 4, 5]
    
    # 计算和
    result = sum_numbers_in_list(test_list)
    
    # 打印结果
    print(f"列表 {test_list} 中数字的和为: {result}")
    
    # 生成随机文件名
    filename = generate_random_filename()
    print(f"随机生成的文件名: {filename}")