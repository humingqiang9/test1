import os
import random
import string

def create_random_file():
    # 生成随机文件名
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    file_path = os.path.join('test_folder', f'{random_name}.py')

    # 创建文件并写入代码
    with open(file_path, 'w') as f:
        f.write('print("Hello from a randomly named file!")\n')

    print(f'File created: {file_path}')

if __name__ == '__main__':
    create_random_file()