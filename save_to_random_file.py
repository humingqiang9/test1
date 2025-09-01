#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
随机文件名生成器
功能：将代码保存到随机命名的文件中
"""

import random
import string
import os


def generate_random_filename(extension=".py"):
    """生成随机文件名"""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"script_{random_chars}{extension}"


def save_code_to_random_file(code_content):
    """将代码内容保存到随机命名的文件中"""
    random_filename = generate_random_filename(".py")
    
    # 确保文件名唯一
    while os.path.exists(random_filename):
        random_filename = generate_random_filename(".py")
    
    with open(random_filename, 'w', encoding='utf-8') as f:
        f.write(code_content)
    
    print(f"代码已保存到随机文件: {random_filename}")
    return random_filename


# 文件复制工具的代码内容
code_content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件复制脚本
功能：将指定文件复制到另一个位置
"""

import shutil
import sys
import os
import random
import string


def generate_random_filename(extension=".py"):
    """生成随机文件名"""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"script_{random_chars}{extension}"


def copy_file(source_path, destination_path):
    """复制文件"""
    try:
        # 确保目标目录存在
        destination_dir = os.path.dirname(destination_path)
        if destination_dir and not os.path.exists(destination_dir):
            os.makedirs(destination_dir)
            
        # 复制文件
        shutil.copy2(source_path, destination_path)
        print(f"文件已成功从 '{source_path}' 复制到 '{destination_path}'")
        return True
    except Exception as e:
        print(f"复制文件时出错: {e}")
        return False


def main():
    if len(sys.argv) != 3:
        print("使用方法: python copy_script.py <源文件路径> <目标文件路径>")
        sys.exit(1)

    source_file = sys.argv[1]
    destination_file = sys.argv[2]
    
    # 检查源文件是否存在
    if not os.path.exists(source_file):
        print(f"错误: 源文件 '{source_file}' 不存在")
        sys.exit(1)
    
    # 执行文件复制
    copy_file(source_file, destination_file)


if __name__ == "__main__":
    main()'''


if __name__ == "__main__":
    # 保存代码到随机命名的文件
    saved_filename = save_code_to_random_file(code_content)
    
    # 显示生成的文件内容
    print("\\n生成的随机文件内容:")
    print("-" * 40)
    with open(saved_filename, 'r', encoding='utf-8') as f:
        print(f.read())