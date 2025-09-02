import random
import string
import os
import shutil
import sys

def generate_random_filename(extension=".py"):
    """生成一个随机文件名"""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"random_script_{random_chars}{extension}"

def copy_self_to_random_file():
    """将此脚本复制到一个随机命名的文件中"""
    try:
        # 获取当前脚本的路径
        current_script = os.path.abspath(sys.argv[0])
        
        # 生成随机文件名
        random_filename = generate_random_filename()
        
        # 确定目标路径（与当前脚本同一目录）
        destination_path = os.path.join(os.path.dirname(current_script), random_filename)
        
        # 复制文件
        shutil.copy2(current_script, destination_path)
        print(f"脚本已成功复制到随机命名的文件: {destination_path}")
        return destination_path
    except Exception as e:
        print(f"复制脚本时发生错误: {e}")
        return None

def main():
    print("正在将脚本复制到随机命名的文件中...")
    copied_file = copy_self_to_random_file()
    
    if copied_file:
        print("复制完成！")
    else:
        print("复制失败！")

# 这是一个示例脚本，它会将自己复制到一个随机命名的文件中
if __name__ == "__main__":
    main()