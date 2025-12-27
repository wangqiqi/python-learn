#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-07 反射（Reflection）
Python魔法学院 - 面向对象编程高级特性示例代码
"""

# ========== 反射 ==========
print("\n" + "=" * 50 + " 反射（Reflection） " + "=" * 50)


class CarReflection:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def honk(self):
        return "鸣笛: 滴滴！"

    def drive(self, speed):
        return f"以{speed}km/h的速度行驶"


# 创建实例
car_reflect = CarReflection("Toyota", "Corolla")

print("基本反射操作:")
# 反射操作
print(
    f"对象的属性和方法: {[attr for attr in dir(car_reflect) if not attr.startswith('__')]}"
)
print(f"有brand属性吗? {hasattr(car_reflect, 'brand')}")
print(f"brand属性值: {getattr(car_reflect, 'brand')}")
print(f"honk方法是否存在: {hasattr(car_reflect, 'honk')}")

# 设置新属性
print("\n动态添加属性:")
setattr(car_reflect, "year", 2023)
setattr(car_reflect, "color", "红色")
print(f"新增的year属性: {car_reflect.year}")
print(f"新增的color属性: {car_reflect.color}")

# 调用方法
print("\n动态调用方法:")
if hasattr(car_reflect, "honk"):
    honk_method = getattr(car_reflect, "honk")
    print(f"调用honk方法: {honk_method()}")

if hasattr(car_reflect, "drive"):
    drive_method = getattr(car_reflect, "drive")
    print(f"调用drive方法: {drive_method(60)}")

# 删除属性
print("\n删除属性:")
print(f"删除前是否有color属性: {hasattr(car_reflect, 'color')}")
delattr(car_reflect, "color")
print(f"删除后是否有color属性: {hasattr(car_reflect, 'color')}")

# 检查对象类型
print("\n类型检查:")
print(f"isinstance检查: {isinstance(car_reflect, CarReflection)}")
print(f"type()函数: {type(car_reflect)}")
print(f"类的__name__: {CarReflection.__name__}")
print(f"模块名: {CarReflection.__module__}")

# 内省类的信息
print("\n类内省:")
print(
    f"类的方法: {[method for method in dir(CarReflection) if not method.startswith('__')]}"
)
print(f"类的基类: {CarReflection.__bases__}")
print(f"类的文档: {CarReflection.__doc__}")

# 动态创建类
print("\n" + "=" * 30 + " 动态创建类 " + "=" * 30)


def create_dynamic_class(class_name, attributes):
    """动态创建类"""
    return type(class_name, (), attributes)


# 创建动态类
DynamicCar = create_dynamic_class(
    "DynamicCar",
    {"brand": "DynamicBrand", "get_brand": lambda self: self.brand},
)

dynamic_car = DynamicCar()
print(f"动态类实例: {dynamic_car.get_brand()}")

# 使用反射实现插件系统
print("\n" + "=" * 30 + " 反射在插件系统中的应用 " + "=" * 30)


class PluginManager:
    def __init__(self):
        self.plugins = {}

    def register_plugin(self, name, plugin_class):
        """注册插件"""
        self.plugins[name] = plugin_class

    def get_plugin(self, name):
        """获取插件"""
        return self.plugins.get(name)

    def list_plugins(self):
        """列出所有插件"""
        return list(self.plugins.keys())

    def execute_plugin_method(self, plugin_name, method_name, *args, **kwargs):
        """动态执行插件方法"""
        plugin_class = self.get_plugin(plugin_name)
        if plugin_class and hasattr(plugin_class, method_name):
            method = getattr(plugin_class, method_name)
            if callable(method):
                return method(*args, **kwargs)
        return None


# 创建插件管理器
pm = PluginManager()


# 注册插件
class EmailPlugin:
    def send(self, to, subject, body):
        return f"发送邮件到 {to}: {subject}"


class SMSPlugin:
    def send(self, to, message):
        return f"发送短信到 {to}: {message}"


pm.register_plugin("email", EmailPlugin)
pm.register_plugin("sms", SMSPlugin)

# 使用插件
print("插件系统演示:")
email_result = pm.execute_plugin_method(
    "email", "send", "user@example.com", "测试邮件", "这是一封测试邮件"
)
sms_result = pm.execute_plugin_method("sms", "send", "13800138000", "测试短信")

print(email_result)
print(sms_result)

print("\n" + "=" * 30 + " 反射的应用场景 " + "=" * 30)
print("1. 插件系统和扩展机制")
print("2. 对象序列化/反序列化")
print("3. 动态配置和设置")
print("4. 调试和测试工具")
print("5. ORM框架")
print("6. API自动生成")

print("\n反射相关内置函数:")
print("hasattr(obj, name) - 检查属性是否存在")
print("getattr(obj, name[, default]) - 获取属性值")
print("setattr(obj, name, value) - 设置属性值")
print("delattr(obj, name) - 删除属性")
print("isinstance(obj, class) - 检查实例类型")
print("issubclass(cls, class) - 检查类继承关系")
