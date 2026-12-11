import os

import yaml

# 写法	作用
# __file__	当前这个 .py 文件的路径
# os.path.abspath(...)	转成绝对路径，避免相对路径的歧义
# os.path.dirname(...)	取上一级目录（去掉最后一段）
# os.path.join(a, b, c)	拼路径，自动用对斜杠（Windows \，Linux /）

# 函数 load_yaml 接收文件名字符串 filename。
# os.path.join 拼接路径：BASE_DIR/data/filename，跨平台兼容。
# with open 以 utf-8 编码打开文件，自动关闭文件。
# yaml.safe_load 安全读取 yaml 文件内容，避免危险反序列化。

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_yaml(filename: str):

    path = os.path.join(BASE_DIR,"data",filename)
    with open(path,encoding="UTF-8") as f:
        return yaml.safe_load(f)
