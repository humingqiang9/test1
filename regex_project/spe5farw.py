# 中国大陆手机号验证正则表达式

import re

def validate_china_mobile(phone_number):
    """
    验证中国大陆手机号码
    规则:
    - 11位数字
    - 以1开头
    - 第二位是3, 4, 5, 7, 8之一
    """
    pattern = r'^1[34578]\d{9}$'
    return bool(re.match(pattern, phone_number))

# 测试用例
test_numbers = [
    "13812345678",  # 有效
    "15900000000",  # 有效
    "19988887777",  # 无效 (第二位是9)
    "1381234567",   # 无效 (位数不足)
    "23812345678",  # 无效 (不以1开头)
]

for number in test_numbers:
    result = validate_china_mobile(number)
    print(f"{number}: {'Valid' if result else 'Invalid'}")
