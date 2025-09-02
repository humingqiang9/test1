import re
import random
import string

def generate_random_filename(extension):
    """生成一个随机文件名"""
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{random_str}.{extension}"

def validate_china_mobile(phone_number):
    """
    使用正则表达式验证中国大陆手机号码
    规则:
    - 11位数字
    - 以1开头
    - 第二位是3, 4, 5, 7, 8之一 (根据常见号段)
    """
    pattern = r'^1[34578]\d{9}$'
    return bool(re.match(pattern, phone_number))

def save_code_and_docs():
    """将正则表达式、函数和说明保存到文件"""
    code_content = '''# 中国大陆手机号验证正则表达式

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
'''
    
    # 生成随机文件名
    filename_py = generate_random_filename('py')
    
    # 保存Python代码文件
    with open(filename_py, 'w', encoding='utf-8') as f:
        f.write(code_content)
        
    # 生成并保存说明文件
    doc_content = '''# 中国大陆手机号验证说明

## 正则表达式
`^1[34578]\d{9}$`

## 规则解释
1. `^` : 匹配字符串的开始
2. `1` : 手机号必须以1开头
3. `[34578]` : 第二位必须是3, 4, 5, 7, 8中的一个
4. `\d{9}` : 后面必须跟9个数字
5. `$` : 匹配字符串的结束

## 注意事项
- 此正则表达式基于常见的中国大陆手机号号段，号段可能会有更新。
- 它只验证格式，不验证号码是否真实存在。
'''
    filename_md = generate_random_filename('md')
    with open(filename_md, 'w', encoding='utf-8') as f:
        f.write(doc_content)
        
    return filename_py, filename_md

if __name__ == "__main__":
    py_file, md_file = save_code_and_docs()
    print(f"代码已保存至: {py_file}")
    print(f"说明文档已保存至: {md_file}")