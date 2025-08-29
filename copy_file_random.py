#!/usr/bin/env python3
"""
文件复制工具
功能：将指定文件复制到目标位置，并使用随机名称保存
"""

import os
import shutil
import random
import string
import sys

def generate_random_filename(extension="", length=8):
    """
    生成随机文件名
    
    Args:
        extension (str): 文件扩展名（可选）
        length (int): 随机字符串长度
    
    Returns:
        str: 随机生成的文件名
    """
    # 生成随机字符序列
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    # 如果提供了扩展名，则添加到文件名末尾
    if extension:
        return f"{random_chars}.{extension}"
    return random_chars

def copy_file_with_random_name(source_path, destination_dir):
    """
    将文件复制到目标目录并使用随机名称保存
    
    Args:
        source_path (str): 源文件路径
        destination_dir (str): 目标目录路径
    
    Returns:
        str: 新文件的完整路径
    """
    # 检查源文件是否存在
    if not os.path.exists(source_path):
        raise FileNotFoundError(f"源文件不存在: {source_path}")
    
    # 检查目标目录是否存在
    if not os.path.exists(destination_dir):
        raise FileNotFoundError(f"目标目录不存在: {destination_dir}")
    
    # 获取文件扩展名
    _, extension = os.path.splitext(source_path)
    
    # 生成随机文件名
    random_name = generate_random_filename(extension.lstrip('.'))  # 移除扩展名前的点
    
    # 构造目标文件路径
    destination_path = os.path.join(destination_dir, random_name)
    
    # 复制文件
    shutil.copy2(source_path, destination_path)
    
    return destination_path

def main():
    """
    主函数
    """
    if len(sys.argv) != 3:
        print("使用方法: python copy_file_random.py <源文件路径> <目标目录>")
        sys.exit(1)
    
    source_file = sys.argv[1]
    dest_directory = sys.argv[2]
    
    try:
        new_file_path = copy_file_with_random_name(source_file, dest_directory)
        print(f"文件已成功复制到: {new_file_path}")
    except Exception as e:
        print(f"复制文件时出错: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()