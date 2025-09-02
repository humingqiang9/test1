import os
import random
import string

# 创建目录
folder_name = 'test_folder'
os.makedirs(folder_name, exist_ok=True)
print(f"目录 '{folder_name}' 创建成功或已存在")

# 生成随机文件名
def generate_random_filename(length=8):
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(length))
    return random_name + '.py'

# 生成随机文件名
filename = generate_random_filename()
file_path = os.path.join(folder_name, filename)

# 要保存的代码内容
code_content = """
# 这是一个示例Python脚本
def hello_world():
    print("Hello, World!")

if __name__ == "__main__":
    hello_world()
"""

# 将代码写入文件
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(code_content)

print(f"代码已保存到文件: {file_path}")