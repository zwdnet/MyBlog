import os
import shutil
import sys

# ../code 里的智能体配置文件不是博文，不能搬进 source/_posts
NOT_POSTS = {"AGENTS.md", "CLAUDE.md"}

gpus = sys.argv[1]
oldpath = os.getcwd()
os.chdir("/home/zym/MyBlog")
for name in os.listdir("../code"):
    if name.endswith(".md") and name not in NOT_POSTS:
        shutil.move(os.path.join("../code", name), os.path.join("source/_posts", name))
if gpus == "test":
    # os.system("hexo clean")
    os.system("hexo generate")
    os.system("hexo server")
elif gpus == "post":
    os.system("hexo clean")
    os.system("hexo generate")
    os.system("hexo deploy")
elif gpus == "push":  #向github同步本地项目
    if os.path.exists("./nohup.out"):
        os.remove("./nohup.out")
    # os.system("nohup sslocal -c /etc/shadowsocks.json &")
    # os.system("git config --global http.proxy \'socks5://127.0.0.1:1080\'")
    # os.system("git config --global https.proxy \'socks5://127.0.0.1:1080\'")
    os.system("hexo clean")
    if os.path.exists("./core"):
        os.remove("./core")
    os.system("git add .")
    message = "增加了一篇博文。"
    command = "git commit -a -m"
    command += ' "'
    command += message
    command += '"'
    os.system(command)
    os.system("git push origin master")
    # os.system("git push -u origin master -f")
    # os.system("git config --global --unset http.proxy")
    # os.system("git config --global --unset https.proxy")
elif gpus == "pull":
    os.system("rm ./nohup.out")
    # os.system("nohup sslocal -c /etc/shadowsocks.json &")
    # os.system("git config --global http.proxy \'socks5://127.0.0.1:1080\'")
    # os.system("git config --global https.proxy \'socks5://127.0.0.1:1080\'")
    os.system("git pull")
elif gpus == "proxy":
    # os.system("nohup sslocal -c /etc/shadowsocks.json &")
    # os.system("git config --global http.proxy \'socks5://127.0.0.1:1080\'")
    # os.system("git config --global https.proxy \'socks5://127.0.0.1:1080\'")
    os.system("hexo clean")
    os.system("hexo generate")
    os.system("hexo deploy")
    # os.system("git config --global --unset http.proxy")
    # os.system("git config --global --unset https.proxy")
elif gpus == "create":
    title = sys.argv[2]
    filename = title + ".md"
    print(title)
    print(filename)
    str = "hexo new \"" + title + "\""
    print(str)
    os.system(str)
    str = "mv ./source/_posts/" + filename + " ../code"
    print(str)
    os.system(str)
    os.system("chown 1001:1001 ../code/*.md")
else:
    print("输入错误，参数必须为test,post,proxy,create+文章标题，如在本地测试用test，如上传并发布用post,如用代理上传用proxy\n")
os.chdir(oldpath)
