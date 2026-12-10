import os
from random import randint


class Game:

    def __init__(self):
        """构造函数"""
        key = randint(1, 3)  # 产生一个1~3的随机数
        if key == 1:
            # 计算机出石头
            self.choice = "Rock"
        elif key == 2:
            # 计算机出剪刀
            self.choice = "Scissors"
        else:
            # 计算机出布
            self.choice = "Paper"
        self.player = None  # 玩家的选择
        self.win = None  # 玩家是否获胜

    def menu(self):
        """玩家选择菜单"""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("*" * 30)
        print("1\t出石头")
        print("2\t出剪刀")
        print("3\t出布")
        print("*" * 30)
        choice = input("请键入您的选择：")
        if choice == "1":
            # 玩家出石头
            self.player = "Rock"
        elif choice == "2":
            # 玩家出剪刀
            self.player = "Scissors"
        elif choice == "3":
            # 玩家出布
            self.player = "Paper"
        else:
            # 玩家输入了无效的出招选项
            input("无效输入！请重新选择...")
            Game.menu(self)  # 重新选择

    def judge(self):
        """游戏结果判断"""
        if self.player == "Rock":
            # 玩家出石头
            print("您的选择：石头")
            if self.choice == "Scissors":
                # 计算机出剪刀
                print("计算机的选择：剪刀")
                self.win = 1  # 玩家获胜
            elif self.choice == "Paper":
                # 计算机出布
                print("计算机的选择：布")
                self.win = -1  # 玩家失败
            else:
                print("计算机的选择：石头")
                self.win = 0  # 平局
        elif self.player == "Scissors":
            # 玩家出剪刀
            print("您的选择：剪刀")
            if self.choice == "Paper":
                # 计算机出布
                print("计算机的选择：布")
                self.win = 1  # 玩家获胜
            elif self.choice == "Rock":
                # 计算机出石头
                print("计算机的选择：石头")
                self.win = -1  # 玩家失败
            else:
                print("计算机的选择：剪刀")
                self.win = 0  # 平局
        else:
            # 玩家出布
            print("您的选择：布")
            if self.choice == "Scissors":
                # 计算机出剪刀
                print("计算机的选择：剪刀")
                self.win = 1  # 玩家获胜
            elif self.choice == "Rock":
                # 计算机出石头
                print("计算机的选择：石头")
                self.win = -1  # 玩家获胜
            else:
                print("计算机的选择：布")
                self.win = 0  # 平局

    def outcome(self):
        """输出游戏结果"""
        if self.win == 1:
            # 玩家获胜
            print("恭喜您获胜！")
        elif self.win == -1:
            # 玩家失败
            print("很可惜您失败了！")
        else:
            # 平局
            print("平局！")

        input("按回车键返回主菜单...")


if __name__ == "__main__":
    while True:  # 主游戏循环
        os.system('cls' if os.name == 'nt' else 'clear')
        print("-" * 30)
        print("欢迎游玩石头剪刀布！")
        print("-" * 30)
        choice = input("按s开始游戏，或按其他键退出：")
        if choice == "s":
            NewGame = Game()  # 创建新游戏实例
            NewGame.menu()  # 显示菜单
            NewGame.judge()  # 判断胜负
            NewGame.outcome()  # 显示结果
        else:
            break
