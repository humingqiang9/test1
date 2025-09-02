import shutil
import random
import string
import os
import sys

def generate_random_filename(extension=".py"):
    """生成一个随机文件名"""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"copied_file_{random_chars}{extension}"

def copy_file(source_path, destination_path):
    """复制文件从源路径到目标路径"""
    try:
        shutil.copy2(source_path, destination_path)
        print(f"文件已成功从 '{source_path}' 复制到 '{destination_path}'")
        return True
    except FileNotFoundError:
        print(f"错误：找不到源文件 '{source_path}'")
        return False
    except PermissionError:
        print(f"错误：没有权限访问文件 '{source_path}' 或 '{destination_path}'")
        return False
    except Exception as e:
        print(f"复制文件时发生错误: {e}")
        return False

def main():
    # 检查命令行参数
    if len(sys.argv) != 2:
        print("使用方法: python file_copy_script.py <源文件路径>")
        sys.exit(1)
    
    source_file = sys.argv[1]
    
    # 检查源文件是否存在
    if not os.path.exists(source_file):
        print(f"错误：源文件 '{source_file}' 不存在")
        sys.exit(1)
    
    # 获取源文件的扩展名
    _, extension = os.path.splitext(source_file)
    
    # 生成随机目标文件名
    random_filename = generate_random_filename(extension)
    
    # 确保目标文件名不会重复
    while os.path.exists(random_filename):
        random_filename = generate_random_filename(extension)
    
    # 执行文件复制
    if copy_file(source_file, random_filename):
        print(f"随机生成的目标文件名: {random_filename}")
        
        # 显示目标文件的信息
        stat = os.stat(random_filename)
        print(f"目标文件大小: {stat.st_size} 字节")
        
        # 如果是文本文件，显示内容（前几行）
        if extension in ['.txt', '.py', '.md']:
            print("\n目标文件的内容 (前10行):")
            with open(random_filename, "r", encoding="utf-8") as f:
                for i, line in enumerate(f):
                    if i >= 10:
                        print("... (文件内容过多，仅显示前10行)")
                        break
                    print(line.rstrip())

if __name__ == "__main__":
    main()