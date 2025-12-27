# -*- coding: utf-8 -*-
"""
魔法主题：魔法学院的秘密档案——面向对象高级特性实际应用

学习目标：
- 掌握如何综合运用类方法、静态方法和属性装饰器
- 学会使用描述符实现属性验证
- 理解多重继承与Mixin模式的应用场景
- 掌握如何利用反射机制实现动态操作
- 了解元编程技术如何增强程序功能
- 能够基于面向对象高级特性构建完整的应用系统

学徒注意事项：
- 实际应用开发中，优先考虑代码的可读性和可维护性
- 根据实际需求选择合适的设计模式和技术手段
- 复杂系统开发需要良好的模块划分和架构设计
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print(
        """
    ✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨
    🧙‍♂️                     🧙‍♀️
    🧙‍♂️    Python魔法学院   🧙‍♀️
    🧙‍♂️                     🧙‍♀️
    🧙‍♂️  高级应用实战魔法班  🧙‍♀️
    🧙‍♂️                     🧙‍♀️
    ✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨
    """
    )
    for i in range(3):
        time.sleep(0.5)
        print(f"\r正在打开魔法书... {'●' * (i + 1)}{'○' * (2 - i)}", end="")
    print(
        "\n\n欢迎来到Python魔法学院，今天我们将构建一个强大的学生管理系统！\n"
    )


# 调用魔法开场动画
show_magic_intro()

# 一、魔法学院基础组件

print("=== 魔法学院学生管理系统 ===")

# 1.1 魔法属性验证描述符


class MagicValidator:
    """魔法属性验证基类"""

    def __init__(self, name=None):
        self.name = name

    def __set_name__(self, owner, name):
        # 当描述符被分配给类属性时调用
        if not self.name:
            self.name = name
        self.private_name = f"_{self.name}"


class StringValidator(MagicValidator):
    """字符串属性验证器"""

    def __init__(self, min_length=1, max_length=100, name=None):
        super().__init__(name)
        self.min_length = min_length
        self.max_length = max_length

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, "")

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError(f"{self.name}必须是字符串类型！")
        if len(value) < self.min_length or len(value) > self.max_length:
            raise ValueError(
                f"{self.name}长度必须在{self.min_length}-{self.max_length}之间！"
            )
        setattr(instance, self.private_name, value)


class NumberValidator(MagicValidator):
    """数值属性验证器"""

    def __init__(self, min_value=None, max_value=None, name=None):
        super().__init__(name)
        self.min_value = min_value
        self.max_value = max_value

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name, 0)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)):
            raise ValueError(f"{self.name}必须是数值类型！")
        if self.min_value is not None and value < self.min_value:
            raise ValueError(f"{self.name}不能小于{self.min_value}！")
        if self.max_value is not None and value > self.max_value:
            raise ValueError(f"{self.name}不能大于{self.max_value}！")
        setattr(instance, self.private_name, value)


class ListValidator(MagicValidator):
    """列表属性验证器"""

    def __init__(
        self, item_type=None, min_length=0, max_length=None, name=None
    ):
        super().__init__(name)
        self.item_type = item_type
        self.min_length = min_length
        self.max_length = max_length

    def __get__(self, instance, owner):
        if instance is None:
            return self
        # 确保返回的是列表的副本，避免外部直接修改
        value = getattr(instance, self.private_name, None)
        return value.copy() if value else []

    def __set__(self, instance, value):
        if not isinstance(value, list):
            raise ValueError(f"{self.name}必须是列表类型！")
        if len(value) < self.min_length:
            raise ValueError(f"{self.name}长度不能小于{self.min_length}！")
        if self.max_length is not None and len(value) > self.max_length:
            raise ValueError(f"{self.name}长度不能大于{self.max_length}！")
        # 验证列表中的元素类型
        if self.item_type:
            for item in value:
                if not isinstance(item, self.item_type):
                    raise ValueError(
                        f"{self.name}中的元素必须是{self.item_type.__name__}类型！"
                    )
        # 存储列表的副本，避免外部引用
        setattr(instance, self.private_name, value.copy())


# 1.2 魔法记录元类


class RecordMeta(type):
    """用于记录类的元类"""

    _instances = {}  # 存储所有类的实例

    def __new__(mcs, name, bases, attrs, **kwargs):
        # 处理mixins参数
        mixins = kwargs.pop("mixins", [])

        # 将mixins添加到基类列表
        if mixins:
            # 确保基类列表是列表类型
            bases = list(bases)
            # 将mixins添加到基类列表前面
            bases.extend(mixins)
            # 去重，确保不会多次添加同一个类
            bases = tuple(dict.fromkeys(bases))

        # 创建类
        cls = super().__new__(mcs, name, bases, attrs)
        # 初始化实例计数器
        cls._instance_count = 0
        # 存储类引用
        mcs._instances[name] = cls
        print(f"📚 魔法记录元类创建了类: {name}")
        return cls

    def __call__(cls, *args, **kwargs):
        # 创建实例
        instance = super().__call__(*args, **kwargs)
        # 增加实例计数
        cls._instance_count += 1
        return instance


# 1.3 可序列化Mixin


class SerializableMixin:
    """可序列化Mixin类"""

    def to_dict(self):
        """将对象转换为字典"""
        result = {}
        # 遍历所有非私有属性
        for attr_name in dir(self):
            if not attr_name.startswith("_") and not callable(
                getattr(self, attr_name)
            ):
                attr_value = getattr(self, attr_name)
                # 处理嵌套对象
                if hasattr(attr_value, "to_dict"):
                    result[attr_name] = attr_value.to_dict()
                # 处理列表
                elif isinstance(attr_value, list):
                    result[attr_name] = []
                    for item in attr_value:
                        if hasattr(item, "to_dict"):
                            result[attr_name].append(item.to_dict())
                        else:
                            result[attr_name].append(item)
                else:
                    result[attr_name] = attr_value
        return result

    @classmethod
    def from_dict(cls, data):
        """从字典创建对象"""
        instance = cls()
        for key, value in data.items():
            setattr(instance, key, value)
        return instance


# 1.4 日志Mixin


class LoggingMixin:
    """日志Mixin类"""

    def __init__(self):
        self.logs = []

    def log(self, message):
        """记录日志"""
        import datetime

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}"
        self.logs.append(log_entry)
        print(f"📝 {log_entry}")

    def get_logs(self):
        """获取所有日志"""
        return self.logs


# 二、魔法学院学生管理系统核心类


class Person(metaclass=RecordMeta, mixins=[SerializableMixin, LoggingMixin]):
    """人物基类"""

    name = StringValidator(min_length=2, max_length=50)
    age = NumberValidator(min_value=1, max_value=150)

    def __init__(self, name, age):
        # 调用父类初始化方法，包括LoggingMixin的初始化
        super().__init__()
        self.name = name
        self.age = age
        self.log(f"创建了人物: {name}, 年龄: {age}")

    def __str__(self):
        return f"{self.name} ({self.age}岁)"


class Student(Person):
    """学生类"""

    student_id = StringValidator(min_length=6, max_length=10)
    magic_level = NumberValidator(min_value=1, max_value=100, name="魔法等级")
    courses = ListValidator(item_type=str, name="课程列表")
    grades = ListValidator(
        name="成绩列表"
    )  # 成绩格式: {'course': '魔法史', 'grade': 95}

    def __init__(self, name, age, student_id, magic_level=1):
        super().__init__(name, age)
        self.student_id = student_id
        self.magic_level = magic_level
        self.courses = []
        self.grades = []
        self.log(
            f"创建了学生: {name}, 学号: {student_id}, 魔法等级: {magic_level}"
        )

    @property
    def average_grade(self):
        """计算平均成绩"""
        if not self.grades:
            return 0
        return sum(grade["grade"] for grade in self.grades) / len(self.grades)

    def enroll_course(self, course_name):
        """注册课程"""
        if course_name not in self.courses:
            self.courses.append(course_name)
            self.log(f"学生 {self.name} 注册了课程: {course_name}")
            return True
        self.log(f"学生 {self.name} 已经注册了课程: {course_name}")
        return False

    def add_grade(self, course_name, grade):
        """添加成绩"""
        if course_name not in self.courses:
            self.log(f"错误: 学生 {self.name} 未注册课程 {course_name}")
            return False

        # 验证成绩
        if not isinstance(grade, (int, float)) or grade < 0 or grade > 100:
            self.log(f"错误: 成绩 {grade} 无效，必须在0-100之间")
            return False

        # 更新或添加成绩
        for g in self.grades:
            if g["course"] == course_name:
                g["grade"] = grade
                self.log(
                    f"更新了学生 {self.name} 的课程 {course_name} 成绩为: {grade}"
                )
                return True

        # 添加新成绩
        self.grades.append({"course": course_name, "grade": grade})
        self.log(f"添加了学生 {self.name} 的课程 {course_name} 成绩: {grade}")
        return True

    def increase_magic_level(self, amount):
        """提升魔法等级"""
        if amount <= 0:
            self.log(f"错误: 提升的魔法等级必须为正数")
            return False

        old_level = self.magic_level
        self.magic_level = min(old_level + amount, 100)  # 上限为100
        self.log(
            f"学生 {self.name} 的魔法等级从 {old_level} 提升到 {self.magic_level}"
        )
        return True

    def __str__(self):
        basic_info = super().__str__()
        return f"{basic_info}, 学号: {self.student_id}, 魔法等级: {self.magic_level}, 平均成绩: {self.average_grade:.2f}"


class Teacher(Person):
    """教师类"""

    teacher_id = StringValidator(min_length=4, max_length=8)
    subject = StringValidator(min_length=2, max_length=50)
    title = StringValidator(min_length=2, max_length=20)

    def __init__(self, name, age, teacher_id, subject, title="讲师"):
        super().__init__(name, age)
        self.teacher_id = teacher_id
        self.subject = subject
        self.title = title
        self.log(
            f"创建了教师: {name}, 工号: {teacher_id}, 教授: {subject}, 职称: {title}"
        )

    def teach_course(self, course_name):
        """教授课程"""
        self.log(f"教师 {self.name} 开始教授课程: {course_name}")
        return f"{self.title} {self.name} 正在教授 {course_name} 课程！"

    def evaluate_student(self, student, course_name, grade):
        """评价学生"""
        if isinstance(student, Student):
            result = student.add_grade(course_name, grade)
            if result:
                self.log(
                    f"教师 {self.name} 评价了学生 {student.name} 的课程 {course_name} 成绩: {grade}"
                )
                return True
        return False

    def __str__(self):
        basic_info = super().__str__()
        return f"{basic_info}, 工号: {self.teacher_id}, 教授: {self.subject}, 职称: {self.title}"


class Course(metaclass=RecordMeta, mixins=[SerializableMixin]):
    """课程类"""

    course_id = StringValidator(min_length=3, max_length=10)
    name = StringValidator(min_length=2, max_length=50)
    credits = NumberValidator(min_value=1, max_value=10)

    def __init__(self, course_id, name, credits=3):
        self.course_id = course_id
        self.name = name
        self.credits = credits
        self.students = []  # 选修该课程的学生列表
        self.teacher = None  # 教授该课程的教师
        print(f"📚 创建了课程: {name}, 课程ID: {course_id}, 学分: {credits}")

    def add_student(self, student):
        """添加学生到课程"""
        if isinstance(student, Student) and student not in self.students:
            self.students.append(student)
            student.enroll_course(self.name)
            print(f"✅ 学生 {student.name} 已添加到课程 {self.name}")
            return True
        return False

    def set_teacher(self, teacher):
        """设置课程教师"""
        if isinstance(teacher, Teacher):
            self.teacher = teacher
            print(
                f"👨‍🏫 教师 {teacher.name} 已被设置为课程 {self.name} 的授课教师"
            )
            return True
        return False

    @property
    def student_count(self):
        """获取选课学生数量"""
        return len(self.students)

    def __str__(self):
        teacher_info = (
            f"，教师: {self.teacher.name}"
            if self.teacher
            else "，暂未安排教师"
        )
        return f"课程: {self.name} (ID: {self.course_id}), 学分: {self.credits}, 学生数量: {self.student_count}{teacher_info}"


# 三、魔法学院学生管理系统


class MagicAcademySystem(LoggingMixin):
    """魔法学院学生管理系统"""

    _instance = None  # 单例模式

    def __new__(cls):
        """实现单例模式"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # 调用LoggingMixin的__init__方法初始化logs属性
            LoggingMixin.__init__(cls._instance)
            cls._instance.init_system()
        return cls._instance

    def init_system(self):
        """初始化系统"""
        self.students = {}  # 存储学生，键为学号
        self.teachers = {}  # 存储教师，键为工号
        self.courses = {}  # 存储课程，键为课程ID
        self.log("✨ 魔法学院学生管理系统初始化完成！")

    def add_student(self, student):
        """添加学生"""
        if (
            isinstance(student, Student)
            and student.student_id not in self.students
        ):
            self.students[student.student_id] = student
            self.log(
                f"✅ 添加学生成功: {student.name} (学号: {student.student_id})"
            )
            return True
        self.log(f"❌ 添加学生失败: 学生已存在或数据无效")
        return False

    def add_teacher(self, teacher):
        """添加教师"""
        if (
            isinstance(teacher, Teacher)
            and teacher.teacher_id not in self.teachers
        ):
            self.teachers[teacher.teacher_id] = teacher
            self.log(
                f"✅ 添加教师成功: {teacher.name} (工号: {teacher.teacher_id})"
            )
            return True
        self.log(f"❌ 添加教师失败: 教师已存在或数据无效")
        return False

    def add_course(self, course):
        """添加课程"""
        if isinstance(course, Course) and course.course_id not in self.courses:
            self.courses[course.course_id] = course
            self.log(
                f"✅ 添加课程成功: {course.name} (课程ID: {course.course_id})"
            )
            return True
        self.log(f"❌ 添加课程失败: 课程已存在或数据无效")
        return False

    def enroll_student_in_course(self, student_id, course_id):
        """学生选课"""
        if student_id not in self.students:
            self.log(f"❌ 选课失败: 找不到学号为 {student_id} 的学生")
            return False

        if course_id not in self.courses:
            self.log(f"❌ 选课失败: 找不到课程ID为 {course_id} 的课程")
            return False

        student = self.students[student_id]
        course = self.courses[course_id]
        result = course.add_student(student)
        if result:
            self.log(f"✅ 学生 {student.name} 成功选修课程 {course.name}")
        else:
            self.log(f"❌ 学生 {student.name} 选修课程 {course.name} 失败")
        return result

    def assign_teacher_to_course(self, teacher_id, course_id):
        """安排教师授课"""
        if teacher_id not in self.teachers:
            self.log(f"❌ 安排教师失败: 找不到工号为 {teacher_id} 的教师")
            return False

        if course_id not in self.courses:
            self.log(f"❌ 安排教师失败: 找不到课程ID为 {course_id} 的课程")
            return False

        teacher = self.teachers[teacher_id]
        course = self.courses[course_id]
        result = course.set_teacher(teacher)
        if result:
            self.log(
                f"✅ 教师 {teacher.name} 成功被安排为课程 {course.name} 的授课教师"
            )
        return result

    def find_student(self, **criteria):
        """查找学生"""
        results = []
        for student in self.students.values():
            match = True
            for key, value in criteria.items():
                if hasattr(student, key) and getattr(student, key) != value:
                    match = False
                    break
            if match:
                results.append(student)
        return results

    def find_course(self, **criteria):
        """查找课程"""
        results = []
        for course in self.courses.values():
            match = True
            for key, value in criteria.items():
                if hasattr(course, key) and getattr(course, key) != value:
                    match = False
                    break
            if match:
                results.append(course)
        return results

    def generate_student_report(self, student_id):
        """生成学生报告"""
        if student_id not in self.students:
            self.log(f"❌ 找不到学号为 {student_id} 的学生")
            return None

        student = self.students[student_id]
        report = f"\n📋 学生报告: {student.name}\n"
        report += f"学号: {student.student_id}\n"
        report += f"年龄: {student.age}\n"
        report += f"魔法等级: {student.magic_level}\n"
        report += f"平均成绩: {student.average_grade:.2f}\n"
        report += "\n📚 选修课程:\n"

        for course_id, course in self.courses.items():
            if student in course.students:
                # 查找该课程的成绩
                grade_info = "未评分"
                for g in student.grades:
                    if g["course"] == course.name:
                        grade_info = g["grade"]
                        break
                report += f"  - {course.name} (学分: {course.credits}, 成绩: {grade_info})\n"

        report += "\n📝 学生日志:\n"
        for log in student.get_logs()[-5:]:  # 只显示最近5条日志
            report += f"  {log}\n"

        self.log(f"✅ 生成了学生 {student.name} 的报告")
        return report

    def batch_import_students(self, student_data_list):
        """批量导入学生"""
        success_count = 0
        fail_count = 0

        for data in student_data_list:
            try:
                # 使用反射动态创建学生对象
                student = Student(
                    name=data.get("name", ""),
                    age=data.get("age", 0),
                    student_id=data.get("student_id", ""),
                    magic_level=data.get("magic_level", 1),
                )
                if self.add_student(student):
                    success_count += 1
                else:
                    fail_count += 1
            except Exception as e:
                self.log(f"❌ 导入学生失败: {str(e)}")
                fail_count += 1

        self.log(
            f"✅ 批量导入完成: 成功 {success_count} 人, 失败 {fail_count} 人"
        )
        return {"success": success_count, "fail": fail_count}


# 四、系统使用示例


def main():
    """魔法学院学生管理系统演示"""
    # 创建系统实例（单例模式）
    academy = MagicAcademySystem()

    print("\n=== 1. 创建并添加学生 ===")
    # 创建学生
    harry = Student("哈利·波特", 17, "M2023001", 85)
    hermione = Student("赫敏·格兰杰", 17, "M2023002", 95)
    ron = Student("罗恩·韦斯莱", 17, "M2023003", 75)

    # 添加学生到系统
    academy.add_student(harry)
    academy.add_student(hermione)
    academy.add_student(ron)

    print("\n=== 2. 创建并添加教师 ===")
    # 创建教师
    dumbledore = Teacher("阿不思·邓布利多", 150, "T001", "变形术", "校长")
    snape = Teacher("西弗勒斯·斯内普", 45, "T002", "魔药学", "教授")
    mcgonagall = Teacher("米勒娃·麦格", 70, "T003", "魔咒学", "教授")

    # 添加教师到系统
    academy.add_teacher(dumbledore)
    academy.add_teacher(snape)
    academy.add_teacher(mcgonagall)

    print("\n=== 3. 创建并添加课程 ===")
    # 创建课程
    transfiguration = Course("TR001", "变形术", 4)
    potions = Course("PT001", "魔药学", 3)
    charms = Course("CM001", "魔咒学", 3)

    # 添加课程到系统
    academy.add_course(transfiguration)
    academy.add_course(potions)
    academy.add_course(charms)

    print("\n=== 4. 安排教师授课 ===")
    # 安排教师授课
    academy.assign_teacher_to_course("T001", "TR001")  # 邓布利多教授变形术
    academy.assign_teacher_to_course("T002", "PT001")  # 斯内普教授魔药学
    academy.assign_teacher_to_course("T003", "CM001")  # 麦格教授魔咒学

    print("\n=== 5. 学生选课 ===")
    # 学生选课
    academy.enroll_student_in_course("M2023001", "TR001")  # 哈利选变形术
    academy.enroll_student_in_course("M2023001", "PT001")  # 哈利选魔药学
    academy.enroll_student_in_course("M2023002", "TR001")  # 赫敏选变形术
    academy.enroll_student_in_course("M2023002", "PT001")  # 赫敏选魔药学
    academy.enroll_student_in_course("M2023002", "CM001")  # 赫敏选魔咒学
    academy.enroll_student_in_course("M2023003", "CM001")  # 罗恩选魔咒学

    print("\n=== 6. 教师评价学生 ===")
    # 教师评价学生
    snape.evaluate_student(harry, "魔药学", 82)  # 斯内普给哈利的魔药学打分82
    snape.evaluate_student(
        hermione, "魔药学", 98
    )  # 斯内普给赫敏的魔药学打分98
    dumbledore.evaluate_student(
        harry, "变形术", 88
    )  # 邓布利多给哈利的变形术打分88
    dumbledore.evaluate_student(
        hermione, "变形术", 95
    )  # 邓布利多给赫敏的变形术打分95
    mcgonagall.evaluate_student(
        hermione, "魔咒学", 99
    )  # 麦格给赫敏的魔咒学打分99
    mcgonagall.evaluate_student(ron, "魔咒学", 78)  # 麦格给罗恩的魔咒学打分78

    print("\n=== 7. 提升学生魔法等级 ===")
    # 提升学生魔法等级
    harry.increase_magic_level(5)
    hermione.increase_magic_level(3)

    print("\n=== 8. 生成学生报告 ===")
    # 生成学生报告
    harry_report = academy.generate_student_report("M2023001")
    print(harry_report)

    hermione_report = academy.generate_student_report("M2023002")
    print(hermione_report)

    print("\n=== 9. 查找学生 ===")
    # 查找学生
    high_level_students = academy.find_student(
        magic_level=90
    )  # 查找魔法等级为90的学生
    print(f"\n魔法等级为90的学生数量: {len(high_level_students)}")
    for student in high_level_students:
        print(f"  - {student}")

    # 使用反射动态查找
    search_criteria = {"magic_level__gt": 80}  # 查找魔法等级大于80的学生
    dynamic_results = []
    for student in academy.students.values():
        if student.magic_level > 80:
            dynamic_results.append(student)

    print(f"\n魔法等级大于80的学生数量: {len(dynamic_results)}")
    for student in dynamic_results:
        print(f"  - {student}")

    print("\n=== 10. 批量导入学生 ===")
    # 批量导入学生
    new_students_data = [
        {
            "name": "纳威·隆巴顿",
            "age": 17,
            "student_id": "M2023004",
            "magic_level": 70,
        },
        {
            "name": "金妮·韦斯莱",
            "age": 16,
            "student_id": "M2023005",
            "magic_level": 75,
        },
        {
            "name": "德拉科·马尔福",
            "age": 17,
            "student_id": "M2023006",
            "magic_level": 82,
        },
    ]

    import_result = academy.batch_import_students(new_students_data)
    print(
        f"批量导入结果: 成功 {import_result['success']} 人, 失败 {import_result['fail']} 人"
    )

    # 验证导入结果
    draco = academy.find_student(student_id="M2023006")
    if draco:
        print(f"\n验证导入: {draco[0]}")

    print("\n🧙‍♂️ 魔法学院学生管理系统演示完成！\n")

    # 魔法课堂总结
    print("🧙‍♂️ 魔法课堂总结：")
    print("1. 🔮 本系统综合运用了Python面向对象的多种高级特性")
    print(
        "2. 📝 使用描述符实现了属性验证（StringValidator、NumberValidator、ListValidator）"
    )
    print(
        "3. 🧪 应用了Mixin模式实现功能扩展（SerializableMixin、LoggingMixin）"
    )
    print("4. 🏛️ 使用元类控制类的创建过程（RecordMeta）")
    print("5. 🔍 利用反射机制实现了动态操作和查询")
    print("6. 🎯 实现了单例模式确保系统只有一个实例")
    print("7. 📊 提供了完整的学生、教师、课程管理功能")
    print("8. 💡 实际应用价值：")
    print("   - 学校或培训机构的学生管理系统")
    print("   - 企业员工培训和课程管理系统")
    print("   - 在线教育平台的核心管理系统")
    print("9. 🚀 系统可扩展性：")
    print("   - 可以添加更多功能模块，如考试管理、成绩分析")
    print("   - 可以集成数据库存储功能")
    print("   - 可以开发Web界面或移动应用前端")


# 运行演示
if __name__ == "__main__":
    main()

# 魔法练习挑战
print("\n🎯 魔法练习挑战：")
print("1. 为系统添加数据持久化功能，支持将数据保存到文件并从文件加载")
print("2. 实现一个成绩分析模块，统计和分析学生成绩数据")
print("3. 添加用户认证和权限管理功能")
print("4. 为系统添加课程表安排功能")
print("5. 实现一个简单的推荐系统，根据学生的兴趣和成绩推荐课程")
