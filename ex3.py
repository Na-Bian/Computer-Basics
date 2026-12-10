import json
import os


class Student:

    def __init__(self, sno, sname, chinese=None, math=None, english=None):
        """构造函数"""
        self.sno = sno
        self.sname = sname
        self.chinese = chinese
        self.math = math
        self.english = english

    def avg_grade(self):
        """计算平均成绩"""
        count = 0  # 有效成绩数目
        total = 0  # 成绩总和
        for grade in (self.chinese, self.math, self.english):
            if grade:
                count += 1
                total += grade
        # 如果没有有效成绩，返回 None
        return None if count == 0 else total / count


def printf(students):
    """学生成绩格式化输出"""
    print(f"{'学号':<15} {'姓名':<14} {'语文成绩':<8} {'数学成绩':<8} {'英语成绩':<8}")
    print('-' * 60)
    for stu in students:
        print(
            f"{stu.sno:<15} {stu.sname:<14} {stu.chinese if stu.chinese else 'N/A':<8} {stu.math if stu.math else 'N/A':<8} {stu.english if stu.english else 'N/A':<8}")


class SelectStudent:
    """查询信息"""

    def __init__(self, students):
        """构造函数"""
        self.student = None
        self.sno = "Unknown"
        self.sname = "Unknown"

        os.system('cls' if os.name == 'nt' else 'clear')
        print("*" * 30)
        print("1\t按学号查询")
        print("2\t按姓名查询")
        print("其他\t返回主菜单")
        print("*" * 30)
        choice = input("请键入您的选择：")
        if choice == '1':
            self.sno = input("请输入学生的学号：")
            for stu in students:
                # 遍历学生集合
                if stu.sno == self.sno:
                    # 查询成功
                    self.sname = stu.sname  # 记录学生的姓名
                    self.student = stu  # 记录找到的学生类
                    printf([stu])

        elif choice == '2':
            self.sname = input("请输入学生的姓名：")
            for stu in students:
                # 遍历学生集合
                if stu.sname == self.sname:
                    # 查询成功
                    self.sno = stu.sno  # 记录学生的学号
                    self.student = stu  # 记录找到的学生类
                    printf([stu])

        else:
            # 取消操作
            input("操作已取消！")

    def is_success(self):
        """判断是否找到"""
        if not self.student:
            if not (self.sno == "Unknown" and self.sname == "Unknown"):
                # 不是取消操作时才输出提示信息
                print(f"学生{self.sname}({self.sno})未找到！")
                input("按回车键返回主菜单...")
            return False
        # 查询成功
        return True


def display_all_information(students):
    """显示所有信息"""
    os.system('cls' if os.name == 'nt' else 'clear')
    if students:
        # 记录不为空
        printf(students)
    else:
        print("没有学生记录！")
    input("按回车键返回主菜单...")


def insert_student(students):
    """录入信息"""
    while True:
        while True:
            sno = input("请输入学生的学号：")
            for student in students:
                if student.sno == sno:
                    # 出现相同记录
                    key = input(f"学生{sno}已存在，请按r重新输入，或按其他键取消本次操作：")
                    if key == 'r':
                        continue
                    else:
                        input("操作已取消，按回车键返回主菜单...")
                        return
            break
        sname = input("请输入学生的姓名：")
        while True:
            chinese_input = input("请输入学生的语文成绩，或按回车跳过：")
            if not chinese_input or chinese_input.isdigit():
                break
            print("输入有误，请重试！")
        while True:
            math_input = input("请输入学生的数学成绩，或按回车跳过：")
            if not math_input or math_input.isdigit():
                break
            print("输入有误，请重试！")
        while True:
            english_input = input("请输入学生的英语成绩，或按回车跳过：")
            if not english_input or english_input.isdigit():
                break
            print("输入有误，请重试！")
        # 初始化该学生
        student = Student(sno, sname, int(chinese_input) if chinese_input else None,
                          int(math_input) if math_input else None,
                          int(english_input) if english_input else None)
        # 添加到学生集合中
        students.append(student)

        key = input("按c以继续添加学生，或按其他键退出：")
        if key.lower() != 'c':
            break


class AnalyseStudent:
    """成绩统计分析"""

    def __init__(self, students):
        """构造函数"""
        if not students:
            # 学生集合为空
            raise ValueError("学生列表为空，请先录入学生信息！")

        self.avg_grades = {}  # 字典avg_grades用于存储每个学生的平均分

        for stu in students:
            # 添加每个学生的平均分
            self.avg_grades[f"{stu.sno} {stu.sname}"] = stu.avg_grade() if stu.avg_grade() else -1  # 如果没有有效成绩，记为-1

    def print_avg_grades(self):
        """学生平均成绩格式化输出"""
        print(f"{'学号':<15} {'姓名':<14} {'平均成绩':<8}")
        print("-" * 60)
        for item in self.avg_grades:
            # 获取学生的学号和姓名
            sno, sname = item.split()
            print(
                f"{sno:<15} {sname:<14} {f"{self.avg_grades[item]:.2f}" if self.avg_grades[item] != -1 else 'N/A':<8}")

    def max_and_min(self):
        """获取最高分和最低分"""
        max_grade = max(self.avg_grades.values())
        min_grade = min(self.avg_grades.values())

        max_students = [key for key, value in self.avg_grades.items() if value == max_grade]  # 最高分的学生
        min_students = [key for key, value in self.avg_grades.items() if value == min_grade]  # 最低分的学生

        # 输出最高分和最低分
        print("\n最高分学生：")
        for max_student in max_students:
            # 分解学生标识为学号和姓名
            sno, sname = max_student.split()
            print(f"{sno} {sname}：{max_grade}分")

        print("\n最低分学生：")
        for min_student in min_students:
            sno, sname = min_student.split()
            print(f"{sno} {sname}：{min_grade}分")

        input("按回车键返回主菜单...")


def sort_student(students):
    """按平均成绩排序"""
    avgs = AnalyseStudent(students)  # 获取学生平均成绩字典
    # 按成绩降序排列
    avgs.avg_grades = dict(sorted(avgs.avg_grades.items(), key=lambda item: item[1], reverse=True))  # 以成绩作为排序关键字
    # 输出排序后的结果
    avgs.print_avg_grades()

    input("按回车键返回主菜单...")


def delete_student(students):
    """删除学生信息"""
    stu = SelectStudent(students)  # 先查询要删除信息的学生
    if stu.is_success():
        # 查询成功
        key = input("请按y确认删除该学生记录：")
        if key.lower() == 'y':
            students.remove(stu.student)  # 从学生集合中删除该学生


def update_student(students):
    """修改学生信息"""
    os.system('cls' if os.name == 'nt' else 'clear')
    stu = SelectStudent(students)  # 先查询要修改信息的学生
    if stu.is_success():
        # 查询成功
        print("*" * 30)
        print("1\t修改学号")
        print("2\t修改姓名")
        print("3\t修改语文成绩")
        print("4\t修改数学成绩")
        print("5\t修改英语成绩")
        print("其他\t返回主菜单")
        print("*" * 30)
        choice = input("请键入您的选择：")

        if choice == "1":
            new_sno = input("请输入新的学号：")
            stu.student.sno = new_sno  # 更新学号


        elif choice == "2":
            new_sname = input("请输入新的姓名：")
            stu.student.sname = new_sname  # 更新姓名

        elif choice == "3":
            while True:
                chinese_input = input("请输入新的语文成绩，或按回车跳过：")
                if not chinese_input or chinese_input.isdigit():
                    break
                print("输入有误，请重试！")
            stu.student.chinese = int(chinese_input) if chinese_input else None  # 更新语文成绩

        elif choice == "4":
            while True:
                math_input = input("请输入新的数学成绩，或按回车跳过：")
                if not math_input or math_input.isdigit():
                    break
                print("输入有误，请重试！")
            stu.student.math = int(math_input) if math_input else None  # 更新数学成绩

        elif choice == "5":
            while True:
                english_input = input("请输入新的英语成绩，或按回车跳过：")
                if not english_input or english_input.isdigit():
                    break
                print("输入有误，请重试！")
            stu.student.english = int(english_input) if english_input else None  # 更新英语成绩

        else:
            # 取消操作
            input("操作已取消！按回车键返回主菜单...")
            return
    else:
        # 取消操作，直接返回
        return

    input("修改成功！按回车键返回主菜单...")


def load_students():
    """从文件加载学生数据"""
    students = []
    if not os.path.exists("data.json"):
        # 检查文件是否存在
        return students

    # 读取本地文件
    with open("data.json", 'r') as file:
        content = file.read().strip()
        if not content:
            # 文件为空
            return students
        # [[学号, 姓名, 语文成绩, 数学成绩, 英语成绩,], [...], ...]
        json_data = json.loads(content)

        # 遍历原始数据
        for stu in json_data:
            # 初始化每个学生
            student = Student(stu[0], stu[1], stu[2], stu[3], stu[4])
            students.append(student)

    return students


if __name__ == '__main__':

    # 读取本地文件
    students = load_students()
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("-" * 30)
        print("欢迎使用学生成绩管理程序")
        print("-" * 30)
        print("*" * 30)
        print("1\t录入信息")
        print("2\t修改信息")
        print("3\t删除信息")
        print("4\t查询信息")
        print("5\t显示所有信息")
        print("6\t统计分析")
        print("7\t成绩排序")
        print("其他\t退出程序")
        print("*" * 30)
        choice = input("请键入您的选择：")

        if choice == "1":
            # 录入信息
            os.system('cls' if os.name == 'nt' else 'clear')
            insert_student(students)

        elif choice == "2":
            # 修改信息
            update_student(students)

        elif choice == "3":
            # 删除信息
            os.system('cls' if os.name == 'nt' else 'clear')
            delete_student(students)

        elif choice == "4":
            # 查询信息
            os.system('cls' if os.name == 'nt' else 'clear')
            query = SelectStudent(students)
            if query.is_success():  # 如果查询失败，输出提示结果，否则等待用户返回
                input("按回车键返回主菜单...")

        elif choice == '5':
            # 显示所有信息
            display_all_information(students)

        elif choice == "6":
            # 统计分析
            os.system('cls' if os.name == 'nt' else 'clear')
            analyse = AnalyseStudent(students)
            analyse.print_avg_grades()  # 输出每个学生的平均成绩
            analyse.max_and_min()  # 输出最高分和最低分

        elif choice == "7":
            # 成绩排序
            os.system('cls' if os.name == 'nt' else 'clear')
            sort_student(students)

        else:
            # 退出程序
            # 将学生集合转换为列表
            json_data = []
            for stu in students:
                # [[学号, 姓名, 语文成绩, 数学成绩, 英语成绩,], [...], ...]
                json_data.append([stu.sno, stu.sname, stu.chinese, stu.math, stu.english])
            with open("data.json", 'w') as file:
                json.dump(json_data, file)

            break
