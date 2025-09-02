import shutil
import random
import string
import os

def generate_random_filename(extension=".py"):
    """生成一个随机文件名"""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"script_{random_chars}{extension}"

def copy_file(source_path, destination_path):
    """将文件从源路径复制到目标路径"""
    try:
        shutil.copy2(source_path, destination_path)
        print(f"文件已成功从 {source_path} 复制到 {destination_path}")
        return True
    except FileNotFoundError:
        print(f"错误: 找不到源文件 {source_path}")
        return False
    except PermissionError:
        print(f"错误: 没有权限访问文件 {source_path} 或 {destination_path}")
        return False
    except Exception as e:
        print(f"复制文件时发生错误: {e}")
        return False

def main():
    # 获取用户输入的源文件路径
    source_file = input("请输入要复制的文件路径: ").strip()
    
    # 检查源文件是否存在
    if not os.path.exists(source_file):
        print(f"错误: 文件 {source_file} 不存在")
        return
    
    # 生成随机目标文件名
    random_filename = generate_random_filename()
    
    # 获取源文件的目录作为目标目录
    source_dir = os.path.dirname(os.path.abspath(source_file)) if not os.path.isdir(source_file) else os.path.abspath(source_file)
    destination_path = os.path.join(source_dir, random_filename)
    
    # 复制文件
    if copy_file(source_file, destination_path):
        print(f"文件已保存到随机命名的文件: {destination_path}")
    else:
        print("文件复制失败")

if __name__ == "__main__":
    main()