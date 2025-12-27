#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧙‍♂️ 装饰器魔法项目实战 - 高级魔法师的装饰器应用案例

本文件是装饰器的实战项目，展示了装饰器在实际魔法项目中的应用场景。
包含魔法日志系统、魔法性能监控、魔法缓存系统、魔法权限控制等实际应用。

魔法难度：🪄🪄🪄🪄
适合等级：高级魔法师学徒
"""

import functools
import time
import logging
import random
from datetime import datetime

# 配置魔法日志系统
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger("魔法学院日志")


# 魔法装饰器项目实战

# 1. 魔法日志装饰器 - 记录魔法咒语的施展情况
def magic_logger(spell):
    """记录魔法咒语施展情况的装饰器"""
    @functools.wraps(spell)
    def wrapper(*args, **kwargs):
        # 记录魔法开始施展的时间
        start_time = datetime.now()
        logger.info(f"🧙‍♂️ 开始施展魔法：{spell.__name__}")
        logger.debug(f"  参数: {args}, {kwargs}")
        
        try:
            # 执行魔法咒语
            result = spell(*args, **kwargs)
            
            # 记录魔法施展成功
            end_time = datetime.now()
            execution_time = (end_time - start_time).total_seconds()
            logger.info(f"✅ 魔法{spell.__name__}施展成功！")
            logger.info(f"  耗时: {execution_time:.4f}秒")
            logger.debug(f"  结果: {result}")
            
            return result
        except Exception as e:
            # 记录魔法施展失败
            end_time = datetime.now()
            execution_time = (end_time - start_time).total_seconds()
            logger.error(f"❌ 魔法{spell.__name__}施展失败！")
            logger.error(f"  错误: {str(e)}")
            logger.error(f"  耗时: {execution_time:.4f}秒")
            raise
    
    return wrapper


# 2. 魔法性能监控装饰器 - 监控魔法咒语的性能
def performance_monitor(spell):
    """监控魔法咒语性能的装饰器

    参数：
        spell (function): 要被装饰的魔法咒语函数
    返回值：
        function: 带有性能监控功能的装饰后函数
    """
    # 初始化性能统计数据
    spell.performance_stats = {
        'calls': 0,
        'total_time': 0,
        'min_time': float('inf'),
        'max_time': 0,
        'failures': 0
    }
    
    @functools.wraps(spell)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        spell.performance_stats['calls'] += 1
        
        try:
            result = spell(*args, **kwargs)
            end_time = time.time()
            execution_time = end_time - start_time
            
            # 更新性能统计
            spell.performance_stats['total_time'] += execution_time
            spell.performance_stats['min_time'] = min(spell.performance_stats['min_time'], execution_time)
            spell.performance_stats['max_time'] = max(spell.performance_stats['max_time'], execution_time)
            
            return result
        except Exception:
            spell.performance_stats['failures'] += 1
            raise
    
    # 添加获取性能报告的方法
    def get_performance_report():
        """获取魔法咒语的性能报告"""
        stats = spell.performance_stats
        if stats['calls'] == 0:
            return "魔法尚未施展过"
        
        avg_time = stats['total_time'] / stats['calls']
        success_rate = ((stats['calls'] - stats['failures']) / stats['calls']) * 100
        
        return (
            f"📊 魔法{spell.__name__}性能报告：\n"\
            f"  施展次数: {stats['calls']}\n"\
            f"  成功次数: {stats['calls'] - stats['failures']}\n"\
            f"  失败次数: {stats['failures']}\n"\
            f"  成功率: {success_rate:.1f}%\n"\
            f"  平均耗时: {avg_time:.4f}秒\n"\
            f"  最短耗时: {stats['min_time']:.4f}秒\n"\
            f"  最长耗时: {stats['max_time']:.4f}秒\n"\
            f"  总耗时: {stats['total_time']:.4f}秒"
        )
    
    wrapper.get_performance_report = get_performance_report
    return wrapper


# 3. 魔法缓存装饰器 - 缓存魔法咒语的结果
def magic_cache(max_size=100):
    """缓存魔法咒语结果的装饰器，可以指定最大缓存大小"""
    def decorator(spell):
        cache = {}  # 缓存字典
        
        @functools.wraps(spell)
        def wrapper(*args, **kwargs):
            # 创建缓存键（只使用位置参数，忽略关键字参数）
            key = str(args)
            
            # 检查缓存中是否有结果
            if key in cache:
                print(f"🧠 魔法{spell.__name__}从记忆水晶中找到了结果！")
                return cache[key]
            
            # 执行魔法咒语
            result = spell(*args, **kwargs)
            
            # 如果缓存已满，删除最早的条目
            if len(cache) >= max_size:
                # 获取第一个键并删除
                first_key = next(iter(cache))
                del cache[first_key]
                print(f"🧹 魔法{spell.__name__}清理了一块记忆水晶空间")
            
            # 存储结果到缓存
            cache[key] = result
            print(f"💎 魔法{spell.__name__}将结果存入记忆水晶")
            
            return result
        
        # 添加清空缓存的方法
        def clear_cache():
            """清空魔法咒语的缓存"""
            cache.clear()
            print(f"✨ 魔法{spell.__name__}的记忆水晶已清空")
        
        wrapper.clear_cache = clear_cache
        return wrapper
    
    return decorator


# 4. 魔法权限控制装饰器 - 控制谁可以施展魔法
def requires_magic_level(min_level):
    """要求魔法师达到最低等级才能施展魔法的装饰器

    参数：
        min_level (int): 施展魔法所需的最低等级
    返回值：
        function: 装饰器函数
    """
    def decorator(spell):
        @functools.wraps(spell)
        def wrapper(magician, *args, **kwargs):
            # 检查魔法师等级
            if hasattr(magician, 'level') and magician.level >= min_level:
                return spell(magician, *args, **kwargs)
            else:
                magician_level = getattr(magician, 'level', '未知')
                raise PermissionError(
                    f"🚫 魔法{spell.__name__}需要至少{min_level}级魔法力才能施展！"\
                    f"当前魔法师等级：{magician_level}")
        
        return wrapper
    
    return decorator


# 5. 魔法重试装饰器 - 失败时自动重试魔法

def retry_on_failure(max_retries=3, delay=1):
    """魔法施展失败时自动重试的装饰器"""
    def decorator(spell):
        @functools.wraps(spell)
        def wrapper(*args, **kwargs):
            retries = 0
            last_exception = None
            
            while retries <= max_retries:
                try:
                    if retries > 0:
                        print(f"🔄 魔法{spell.__name__}正在重试... (第{retries}次)")
                        time.sleep(delay)  # 等待一段时间后重试
                    
                    return spell(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    retries += 1
            
            # 达到最大重试次数仍然失败
            print(f"💀 魔法{spell.__name__}重试{max_retries}次后仍然失败！")
            raise last_exception
        
        return wrapper
    
    return decorator


# 魔法项目实战示例

# 魔法师类
def create_magician(name, level):
    """创建一个魔法师对象"""
    magician = type('Magician', (object,), {
        'name': name,
        'level': level,
        '__str__': lambda self: f"魔法师{self.name} (等级{self.level})"
    })
    return magician()


# 各种实际应用的魔法咒语

@magic_logger
@performance_monitor
def analyze_magic_energy(energy_source):
    """分析魔法能量源的成分"""
    print(f"🔬 正在分析{energy_source}的魔法能量成分...")
    time.sleep(0.5)  # 模拟分析时间
    return f"{energy_source}的魔法能量分析完成：含有火属性40%、水属性30%、风属性20%、土属性10%"


@magic_logger
@magic_cache(max_size=10)
def calculate_spell_power(spell_name, caster_level, mana_input):
    """计算魔法咒语的威力"""
    print(f"⚡ 正在计算{spell_name}的魔法威力...")
    time.sleep(1)  # 模拟计算时间
    base_power = len(spell_name) * 10  # 基础威力与咒语名称长度相关
    level_multiplier = 1 + (caster_level / 100)  # 等级加成
    mana_multiplier = 1 + (mana_input / 1000)  # 魔力加成
    return int(base_power * level_multiplier * mana_multiplier)


@requires_magic_level(5)
@magic_logger
def cast_fireball(magician, target, power):
    """施展火球魔法"""
    print(f"🔥 魔法师{magician.name}向{target}释放了火球魔法！")
    time.sleep(0.3)
    return f"火球魔法命中{target}，造成{power}点伤害！"


@retry_on_failure(max_retries=3, delay=0.5)
@magic_logger
def scry_future(target):
    """预言术 - 窥探未来，但有一定失败概率"""
    print(f"🔮 正在窥探{target}的未来...")
    time.sleep(1)
    
    # 30%的概率失败
    if random.random() < 0.3:
        raise RuntimeError("预言被迷雾遮挡，无法看清未来！")
    
    futures = [
        f"{target}将会发现一个强大的魔法宝藏",
        f"{target}将遇到一位强大的魔法导师",
        f"{target}将经历一场艰难的魔法试炼",
        f"{target}将发明一种新的魔法咒语",
        f"{target}将在魔法竞技中获得胜利"
    ]
    
    return random.choice(futures)


# 主程序 - 装饰器魔法项目实战演示
def main():
    """装饰器魔法项目实战演示"""
    print("\n" + "="*60)
    print("🧙‍♂️ 装饰器魔法项目实战 - 高级魔法师的装饰器应用案例")
    print("="*60 + "\n")
    
    # 创建魔法师
    apprentice = create_magician("哈利", 3)  # 学徒魔法师（等级3）
    wizard = create_magician("邓布利多", 9)   # 高级魔法师（等级9）
    
    print(f"✨ 创建了两位魔法师：\n  {apprentice}\n  {wizard}\n")
    
    # 1. 测试魔法日志和性能监控装饰器
    print("\n" + "-"*60)
    print("📝 测试魔法日志和性能监控装饰器")
    print("-"*60)
    
    for _ in range(3):
        analyze_magic_energy("魔法水晶")
    
    # 查看性能报告
    print("\n" + analyze_magic_energy.get_performance_report())
    
    # 2. 测试魔法缓存装饰器
    print("\n" + "-"*60)
    print("💎 测试魔法缓存装饰器")
    print("-"*60)
    
    # 第一次调用，不会使用缓存
    calculate_spell_power("火球术", 5, 100)
    
    # 第二次调用相同参数，应该使用缓存
    calculate_spell_power("火球术", 5, 100)
    
    # 调用不同参数，不会使用缓存
    calculate_spell_power("闪电术", 7, 150)
    
    # 清空缓存
    calculate_spell_power.clear_cache()
    
    # 再次调用，应该重新计算
    calculate_spell_power("火球术", 5, 100)
    
    # 3. 测试魔法权限控制装饰器
    print("\n" + "-"*60)
    print("🔐 测试魔法权限控制装饰器")
    print("-"*60)
    
    try:
        # 学徒魔法师尝试施展需要等级5的魔法
        cast_fireball(apprentice, "敌人", 100)
    except PermissionError as e:
        print(f"❌ 权限错误: {e}")
    
    # 高级魔法师施展相同魔法
    result = cast_fireball(wizard, "敌人", 200)
    print(f"✅ 结果: {result}")
    
    # 4. 测试魔法重试装饰器
    print("\n" + "-"*60)
    print("🔄 测试魔法重试装饰器")
    print("-"*60)
    
    try:
        # 尝试窥探未来，可能需要重试
        future = scry_future("哈利")
        print(f"🔮 预言结果: {future}")
    except Exception as e:
        print(f"❌ 预言失败: {e}")
    
    print("\n" + "="*60)
    print("🎉 装饰器魔法项目实战完成！")
    print("="*60)


# 运行主程序
if __name__ == "__main__":
    main()