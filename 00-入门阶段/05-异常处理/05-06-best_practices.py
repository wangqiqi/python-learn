# -*- coding: utf-8 -*-
"""💎 异常处理的最佳实践魔法

学习目标：
- 掌握异常处理的最佳实践原则
- 理解如何编写优雅、健壮的异常处理代码
- 学习在实际项目中应用异常处理的技巧

学徒注意事项：
- 记住捕获特定异常而非通用异常的重要性
- 学习提供有用的错误信息
- 理解资源管理的最佳方式"""

import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python异常处理魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天我们将学习异常处理的最佳实践，\n让你的魔法代码更加健壮和优雅！\n"
    )


show_magic_intro()

print("===== 💎 异常处理的最佳实践魔法 =====")
print("学习异常处理的最佳实践，让你的魔法更加高效和强大！\n")

# 示例11：异常处理的最佳实践
print("📜 正在学习'完美防护'最佳实践魔法...")


def read_magic_spellbook(spellbook_path):
    """读取魔法咒语书，展示异常处理的最佳实践"""
    try:
        # 1. 验证参数，就像检查魔法书是否真实一样
        if not spellbook_path:
            raise ValueError("❌ 魔法错误：咒语书路径不能为空！")

        # 2. 使用with语句自动管理资源
        with open(spellbook_path, "r", encoding="utf-8") as spellbook:
            spell = spellbook.read()
            return spell
    except FileNotFoundError:
        # 3. 捕获特定异常并提供有用的错误信息
        raise FileNotFoundError(
            f"❌ 魔法错误：找不到咒语书 '{spellbook_path}'！它可能被其他魔法师借走了。"
        )
    except PermissionError:
        # 4. 捕获特定异常并提供有用的错误信息
        raise PermissionError(
            f"❌ 魔法错误：没有权限读取咒语书 '{spellbook_path}'！这是一本受到魔法保护的书。"
        )
    except UnicodeDecodeError:
        # 5. 捕获特定异常并提供有用的错误信息
        raise UnicodeDecodeError(
            "utf-8",
            b"",
            0,
            1,
            f"❌ 魔法错误：咒语书 '{spellbook_path}' 不是有效的魔法文字编码！",
        )
    except Exception as e:
        # 6. 捕获其他异常并添加上下文信息
        raise RuntimeError(
            f"❌ 魔法错误：读取咒语书 '{spellbook_path}' 时发生未知异常！"
        ) from e


try:
    print("\n🧪 尝试读取一本神秘的咒语书：")
    spell = read_magic_spellbook("forbidden_spellbook.txt")
    print(f"✨ 成功读取咒语书：{spell[:50]}...")
except Exception as e:
    print(f"🔍 发生异常：{e}")
    if e.__cause__:
        print(f"🔍 根本原因：{e.__cause__}")

# 互动小挑战：创建你自己的魔法异常
print("\n🎮 互动小挑战：创建你自己的魔法异常！")
print("\n任务描述：")
print("1. 创建一个名为`MagicSpellError`的自定义异常类")
print("2. 创建至少两个子类，如`FireSpellError`和`WaterSpellError`")
print("3. 编写一个`cast_spell`函数，根据咒语类型检查是否会引发相应的异常")
print("4. 测试你的自定义异常是否能正常工作")

print("\n💡 提示：你可以参考前面的`MagicError`和它的子类来实现")

# 炫酷的结束动画
print("\n🎉 恭喜你完成了异常处理魔法的学习！")
print("现在你已经掌握了保护程序免受意外情况影响的强大魔法！")
import time

for i in range(5, 0, -1):
    print("✨ " * i, end="\r")
    time.sleep(0.3)
print(
    "\n🧙‍♂️ 记住：优秀的魔法师不仅要会施展强大的魔法，还要能优雅地处理魔法失误！"
)
print("下次我们将学习更多的Python魔法，再见！👋")

print("\n🏆 异常处理最佳实践总结：")
print("1. 始终捕获特定的异常类型，而不是使用通用的except Exception")
print("2. 提供清晰、有用的错误信息，帮助定位问题")
print("3. 使用with语句自动管理资源，避免资源泄漏")
print("4. 在抛出异常时保留原始异常的上下文信息")
print("5. 验证输入参数，尽早捕获潜在的问题")
print("6. 异常处理应该放在合适的抽象层次")
