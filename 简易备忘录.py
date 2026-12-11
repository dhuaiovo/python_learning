import os
import datetime
import time

# 备忘录保存的文件名
FILE_NAME = "my_memo.txt"

# 在最开头定义好颜色（也就是给颜色起个外号）
COLOR_BLUE = "\033[38;2;152;180;206m"
COLOR_RESET = "\033[0m"

def show_menu():
    print("\n=== 我的备忘录 ===")
    print("1. 查看备忘录")
    print("2. 写新备忘")
    print("3. 退出")
    print("4. 清空备忘录")
    print("5. 提交已完成")
    user_choice = input("请选择操作：")
    return user_choice

def read_memo():
    lines = []  # 先准备一个空列表（兜底）
    print(COLOR_BLUE + "\n===备忘录内容===" + COLOR_RESET)

    # 如果文件存在，就去读出来覆盖掉空列表
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            lines = f.readlines()

    # 现在，不管是“文件本来就不存在”，还是“文件存在但里面没字”，lines 都是空列表 []
    # 在 Python 里，空列表 [] 在 if 判断里相当于 False
    if not lines:
        print(COLOR_BLUE + "\n备忘录还是空的哦。" + COLOR_RESET)
        return

    # 如果代码能走到这里，说明 lines 里肯定有东西！
    for index, line in enumerate(lines, start=1):
        print(f"{COLOR_BLUE}{index}. {line.strip()}{COLOR_RESET}")

def write_memo():
    content = input("\n请输入你要记住的事：")
    now_time = datetime.datetime.now().strftime("%m-%d %H:%M:%S")
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"{content}[{now_time}]\n")
    print("\n写好啦！")

def clear_memo():
    # 用 "w" 模式打开，会直接清空原有内容
    with open(FILE_NAME, "w", encoding="utf-8"):
        pass  # 什么都不写，直接关上
    print("\n备忘录已清空！")


def delete_memo():
    lines = []

    print(COLOR_BLUE + "\n===当前备忘录===" + COLOR_RESET)

    #依旧管家检查
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            lines = f.readlines()

    if not lines:
        print(COLOR_BLUE + "\n备忘录空空如也......" + COLOR_RESET)
        return

    # 先展示一下，让用户知道有哪些序号

    for index, line in enumerate(lines, start=1):
        print(f"{COLOR_BLUE}{index}. {line.strip()}{COLOR_RESET}")

    # 让用户输入要删的序号·
    try:
        num = int(input("\n请输入你完成的序号："))
        # 防呆设计：如果用户输的不是数字，或者超出范围怎么办？
    except ValueError:
        print("\n这可不是一个序号。")
        return

    # 注意：人类从 1 开始数，列表从 0 开始数
    target_index = num - 1

    if target_index < 0 or target_index >= len(lines):
        print("\n没有这个序号哦！")
        return

    # 从列表里干掉这一行
    lines.pop(target_index)

    # 把剩下的重新写回文件（用 "w" 覆盖）
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        f.writelines(lines)  # 把列表里的所有行一次性写进去

    print(f"\n太好了，第 {num} 条已经完成啦！")

# 主程序
while True:
    choice = show_menu()
    if choice == "1":
        read_memo()
    elif choice == "2":
        write_memo()
    elif choice == "3":
        print("\n拜拜，明天见！")
        time.sleep(3)
        break
    elif choice == "4":
        clear_memo()
    elif choice == "5":
        delete_memo()
    else:
        print("\n只有 1、2、3、4、5哦！")
