# -*- coding: utf-8 -*-
"""魔法学院学生管理系统：综合应用数据结构

学习目标：
- 掌握如何在实际项目中综合应用各种数据结构
- 理解面向对象编程的基本概念和实践
- 学会设计和实现简单的管理系统
- 了解如何处理嵌套数据结构和复杂数据关系

学徒注意事项：
- 重点关注系统的整体设计和数据结构选择
- 练习时注意类的方法实现和数据处理逻辑
- 可尝试扩展系统功能或优化现有实现
"""
import time
from typing import Dict, List, Tuple, Set


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法学院学生管理系统！✨")
    print("正在启动魔法水晶球...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法水晶球已启动！\n")


show_magic_intro()

# =======================================================
# 📜 第六部分：魔法学院学生管理系统
# =======================================================
print("===== 📜 魔法学院学生管理系统：数据结构的实际应用 ======")
time.sleep(1)

# 6.1 创建魔法学院学生管理系统
print("\n🧙‍♂️ 6.1 创建魔法学院学生管理系统")
time.sleep(0.5)


class MagicAcademySystem:
    """魔法学院学生管理系统，使用多种数据结构来管理学生信息"""

    def __init__(self):
        # 使用字典存储学生信息，键为学生ID，值为学生详细信息
        self.students: Dict[int, Dict] = {}
        # 使用集合存储所有学院名称
        self.houses: Set[str] = set()
        # 使用列表存储所有的魔法课程
        self.courses: List[str] = []
        # 使用嵌套字典存储学生的课程成绩
        self.grades: Dict[int, Dict[str, float]] = {}
        # 系统中的下一个学生ID
        self.next_id: int = 1

        print("\n✨ 魔法学院学生管理系统已初始化完成！")
        print("系统使用的主要数据结构：")
        print("📚 字典 (Dict)：存储学生信息和成绩")
        print("🔗 集合 (Set)：存储学院名称（自动去重）")
        print("📋 列表 (List)：存储课程信息")

    def add_student(
        self, name: str, house: str, age: int, magic_type: str
    ) -> int:
        """添加新学生到学院系统"""
        student_id = self.next_id
        self.students[student_id] = {
            "id": student_id,
            "name": name,
            "house": house,
            "age": age,
            "magic_type": magic_type,
        }
        # 将学院名称添加到集合中
        self.houses.add(house)
        # 初始化该学生的成绩字典
        self.grades[student_id] = {}
        # 更新下一个学生ID
        self.next_id += 1

        return student_id

    def add_course(self, course_name: str) -> None:
        """添加新课程到学院系统"""
        if course_name not in self.courses:
            self.courses.append(course_name)
            # 为每个现有学生初始化这门课程的成绩为0
            for student_id in self.students:
                self.grades[student_id][course_name] = 0.0
            return True
        return False

    def assign_grade(
        self, student_id: int, course_name: str, grade: float
    ) -> bool:
        """为学生分配课程成绩"""
        if student_id in self.grades and course_name in self.courses:
            self.grades[student_id][course_name] = grade
            return True
        return False

    def get_student_by_id(self, student_id: int) -> Dict or None:
        """根据学生ID获取学生信息"""
        return self.students.get(student_id)

    def get_students_by_house(self, house: str) -> List[Dict]:
        """获取特定学院的所有学生"""
        return [
            student
            for student in self.students.values()
            if student["house"] == house
        ]

    def get_students_by_magic_type(self, magic_type: str) -> List[Dict]:
        """获取特定魔法类型的所有学生"""
        return [
            student
            for student in self.students.values()
            if student["magic_type"] == magic_type
        ]

    def get_top_students_in_course(
        self, course_name: str, limit: int = 3
    ) -> List[Tuple[int, float]]:
        """获取特定课程成绩最高的几名学生"""
        if course_name not in self.courses:
            return []

        # 创建学生ID和成绩的元组列表
        student_grades = [
            (student_id, grade)
            for student_id, grades in self.grades.items()
            for course, grade in grades.items()
            if course == course_name
        ]

        # 按成绩降序排序
        student_grades.sort(key=lambda x: x[1], reverse=True)

        # 返回前limit个学生
        return student_grades[:limit]

    def get_average_grade_by_house(self) -> Dict[str, float]:
        """计算每个学院的平均成绩"""
        # 初始化每个学院的总成绩和学生数
        house_totals: Dict[str, Tuple[float, int]] = {
            house: (0.0, 0) for house in self.houses
        }

        # 遍历所有学生的成绩
        for student_id, student_info in self.students.items():
            house = student_info["house"]
            # 获取该学生的所有成绩
            student_grades = list(self.grades[student_id].values())
            if student_grades:
                # 计算该学生的平均成绩
                avg_grade = sum(student_grades) / len(student_grades)
                # 更新学院的总成绩和学生数
                current_total, current_count = house_totals[house]
                house_totals[house] = (
                    current_total + avg_grade,
                    current_count + 1,
                )

        # 计算每个学院的平均成绩
        house_averages: Dict[str, float] = {}
        for house, (total, count) in house_totals.items():
            if count > 0:
                house_averages[house] = total / count

        return house_averages

    def display_student_info(self, student_id: int) -> None:
        """显示学生的详细信息"""
        student = self.get_student_by_id(student_id)
        if student:
            print(f"\n✨ 学生信息：")
            print(f"🎓 ID: {student['id']}")
            print(f"📛 姓名: {student['name']}")
            print(f"🏰 学院: {student['house']}")
            print(f"🎂 年龄: {student['age']}")
            print(f"🔮 魔法类型: {student['magic_type']}")
            print(f"📚 成绩:")
            for course, grade in self.grades[student_id].items():
                print(f"   - {course}: {grade}")
        else:
            print(f"❌ 未找到ID为 {student_id} 的学生！")


# 6.2 使用魔法学院学生管理系统
print("\n🧙‍♂️ 6.2 使用魔法学院学生管理系统")
time.sleep(0.5)

# 创建系统实例
academy = MagicAcademySystem()
time.sleep(1)

# 添加课程
print("\n✨ 添加魔法课程！")
academy.add_course("基础咒语学")
academy.add_course("魔法历史")
academy.add_course("魔药学")
academy.add_course("变形术")
print(f"\n已添加的课程: {academy.courses}")
time.sleep(1)

# 添加学生
print("\n✨ 添加魔法学生！")
student_ids = []
student_ids.append(academy.add_student("哈利·波特", "格兰芬多", 11, "变形术"))
student_ids.append(
    academy.add_student("赫敏·格兰杰", "格兰芬多", 11, "全能型")
)
student_ids.append(
    academy.add_student("罗恩·韦斯莱", "格兰芬多", 11, "咒语学")
)
student_ids.append(
    academy.add_student("德拉科·马尔福", "斯莱特林", 11, "黑魔法防御")
)
student_ids.append(academy.add_student("秋·张", "拉文克劳", 12, "飞行术"))
student_ids.append(
    academy.add_student("塞德里克·迪戈里", "赫奇帕奇", 13, "魔药学")
)
print(f"\n已添加的学院: {academy.houses}")
time.sleep(1)

# 为学生分配成绩
print("\n✨ 为学生分配魔法课程成绩！")
academy.assign_grade(student_ids[0], "基础咒语学", 90)
academy.assign_grade(student_ids[0], "魔法历史", 85)
academy.assign_grade(student_ids[0], "魔药学", 78)
academy.assign_grade(student_ids[0], "变形术", 95)

academy.assign_grade(student_ids[1], "基础咒语学", 98)
academy.assign_grade(student_ids[1], "魔法历史", 99)
academy.assign_grade(student_ids[1], "魔药学", 92)
academy.assign_grade(student_ids[1], "变形术", 97)

academy.assign_grade(student_ids[2], "基础咒语学", 82)
academy.assign_grade(student_ids[2], "魔法历史", 75)
academy.assign_grade(student_ids[2], "魔药学", 80)
academy.assign_grade(student_ids[2], "变形术", 78)

academy.assign_grade(student_ids[3], "基础咒语学", 88)
academy.assign_grade(student_ids[3], "魔法历史", 80)
academy.assign_grade(student_ids[3], "魔药学", 85)
academy.assign_grade(student_ids[3], "变形术", 82)

academy.assign_grade(student_ids[4], "基础咒语学", 85)
academy.assign_grade(student_ids[4], "魔法历史", 90)
academy.assign_grade(student_ids[4], "魔药学", 88)
academy.assign_grade(student_ids[4], "变形术", 86)

academy.assign_grade(student_ids[5], "基础咒语学", 92)
academy.assign_grade(student_ids[5], "魔法历史", 94)
academy.assign_grade(student_ids[5], "魔药学", 96)
academy.assign_grade(student_ids[5], "变形术", 91)

time.sleep(1)

# 显示学生信息
print("\n✨ 显示学生详细信息！")
academy.display_student_info(student_ids[0])  # 显示哈利·波特的信息
time.sleep(1)

# 查询特定学院的学生
print("\n✨ 查询格兰芬多学院的所有学生！")
gryffindor_students = academy.get_students_by_house("格兰芬多")
print(f"格兰芬多学院共有 {len(gryffindor_students)} 名学生:")
for student in gryffindor_students:
    print(f"  - {student['name']} (ID: {student['id']})")
time.sleep(1)

# 查询变形术魔法类型的学生
print("\n✨ 查询变形术魔法类型的所有学生！")
transfiguration_students = academy.get_students_by_magic_type("变形术")
print(f"变形术魔法类型共有 {len(transfiguration_students)} 名学生:")
for student in transfiguration_students:
    print(f"  - {student['name']} (ID: {student['id']})")
time.sleep(1)

# 获取变形术课程成绩最高的3名学生
print("\n✨ 获取变形术课程成绩最高的3名学生！")
top_transfiguration = academy.get_top_students_in_course("变形术", 3)
print("变形术课程成绩排名前三的学生:")
for i, (student_id, grade) in enumerate(top_transfiguration, 1):
    student_name = academy.get_student_by_id(student_id)["name"]
    print(f"  {i}. {student_name}: {grade}")
time.sleep(1)

# 获取各学院的平均成绩
print("\n✨ 获取各学院的平均成绩！")
house_averages = academy.get_average_grade_by_house()
print("各学院平均成绩:")
for house, avg_grade in sorted(
    house_averages.items(), key=lambda x: x[1], reverse=True
):
    print(f"  - {house}: {avg_grade:.2f}")

time.sleep(1)

# =======================================================
# 🎉 魔法学院学生管理系统演示完成！
# =======================================================
print("\n\n✨✨✨ 恭喜你完成了魔法学院学生管理系统的学习！ ✨✨✨")
print("\n通过这个系统，你已经学会了如何实际应用不同的数据结构：")
print("📚 字典 (Dict): 存储学生信息和成绩，实现快速查找")
print("🔗 集合 (Set): 存储学院名称，自动去重")
print("📋 列表 (List): 存储课程信息，保持添加顺序")
print("🔄 元组 (Tuple): 用于临时数据存储和返回多个值")
print("\n同时，你也学习了这些高级编程概念：")
print("📦 面向对象编程: 使用类来组织代码和数据")
print("🔍 数据查询与过滤: 使用列表推导式和条件筛选")
print("📊 数据分析: 计算平均值、排序等操作")
print("\n记住：选择合适的数据结构，是编写高效、可维护魔法程序的关键！")
print("\n🎓 恭喜你完成了魔法数据结构的全部学习！ 🎓")
