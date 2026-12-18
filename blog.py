# coding:utf-8
# 在本地创建发布博客文章
import os
import sys
from functools import wraps
import time


# 在本地创建博客并发布
def run(gpus):
    # 在本地创建博客并复制到当前目录
    if gpus == "create":
        s = "python3 make.py create \"" + sys.argv[2] + "\""
        os.system(s)
        # 将博客文件复制到本地
        os.system("cp ../code/*.md .")
        # 删除code目录里的博客文件
        os.system("rm ../code/*.md")
    # 将编辑好的博客文件放入code目录并发表
    elif gpus == "post":
        # 不上传，直接发表
        if len(sys.argv) > 2:
            os.system("cp " + sys.argv[2] + ".md ../code/")
        os.system("python3 make.py post")
    # 将博客源码上传至github
    elif gpus == "push":
        os.system("python3 make.py push")
    else:
        print("输入错误，第一个参数应为create, post和push之一，第二个参数为博客文章标题。")


if __name__ == "__main__":
    run(sys.argv[1])
