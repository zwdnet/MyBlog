# coding:utf-8
# 在服务器上创建发布博客文章
import os
import shlex
import sys
from functools import wraps
import time

BLOG = "/home/zym/MyBlog"


# 非交互 ssh 不读 .bashrc，不加载 nvm 就找不到 hexo
def remote(server, cmd, detach=False):
    inner = ". ~/.nvm/nvm.sh && cd " + BLOG + " && " + cmd
    if detach:
        # 后台跑，输出写日志，ssh 立即返回
        inner = "nohup bash -c " + shlex.quote(inner) + " > " + BLOG + "/nohup.out 2>&1 < /dev/null &"
    return "ssh zym@" + server + " " + shlex.quote(inner)


# 在服务器上创建博客并发布
def run(gpus, server):
    # 在服务器上创建博客并复制到本地
    if gpus == "create":
        title = sys.argv[2]
        os.system(remote(server, "hexo new " + shlex.quote(title)))
        # 将博客文件传回
        os.system("scp " + shlex.quote("zym@" + server + ":" + BLOG + "/source/_posts/" + title + ".md") + " .")
    # 将编辑好的博客文件上传并发表
    elif gpus == "post":
        # 不上传，直接发表
        if len(sys.argv) > 2:  # 上传文件并发表
            os.system("scp " + shlex.quote(sys.argv[2] + ".md") + " " + shlex.quote("zym@" + server + ":" + BLOG + "/source/_posts/"))
        os.system(remote(server, "hexo clean && hexo generate && hexo deploy", detach=True))
    # 将博客源码上传至github
    elif gpus == "push":
        os.system(remote(server, "python3 " + BLOG + "/make.py push"))
    else:
        print("输入错误，第一个参数应为create, post和push之一，第二个参数为博客文章标题。")


if __name__ == "__main__":
    gpus = sys.argv[1]
    # 读取服务器IP地址，自己编辑serviceIP.txt去
    with open("serviceIP.txt", "rt") as f:
        server = f.read().strip()
    run(gpus, server)
