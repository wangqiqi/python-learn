#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试content_templates.py模块中的所有函数
"""

import sys
import os
from content_templates import *

def test_all_templates():
    """测试所有模板函数"""
    print("=== 开始测试 content_templates.py ===")
    
    # 定义需要测试的函数和它们的预期返回类型
    functions_to_test = [
        ('get_app_init_content', None),
        ('get_config_content', None),
        ('get_user_model_content', None),
        ('get_post_model_content', None),
        ('get_comment_model_content', None),
        ('get_main_blueprint_content', None),
        ('get_auth_blueprint_content', None),
        ('get_blog_blueprint_content', None),
        ('get_auth_forms_content', None),
        ('get_blog_forms_content', None),
        ('get_base_html_content', None),
        ('get_home_html_content', None),
        ('get_css_styles_content', None),
        ('get_js_content', None),
        ('get_run_script_content', None),
        ('get_requirements_content', None),
    ]
    
    # 测试每个函数
    success_count = 0
    error_count = 0
    
    for func_name, expected_type in functions_to_test:
        try:
            # 获取函数对象
            func = globals().get(func_name)
            if func is None:
                print(f"❌ 错误: 找不到函数 '{func_name}'")
                error_count += 1
                continue
            
            # 调用函数
            result = func()
            
            # 验证结果
            if result is None:
                print(f"❌ 错误: 函数 '{func_name}' 返回 None")
                error_count += 1
            elif not isinstance(result, str):
                print(f"❌ 错误: 函数 '{func_name}' 返回类型不是字符串 (返回了 {type(result).__name__})")
                error_count += 1
            elif len(result.strip()) == 0:
                print(f"❌ 错误: 函数 '{func_name}' 返回空字符串")
                error_count += 1
            else:
                print(f"✅ 成功: 函数 '{func_name}' 返回了有效内容 (长度: {len(result)} 字符)")
                success_count += 1
        except Exception as e:
            print(f"❌ 错误: 执行函数 '{func_name}' 时发生异常: {str(e)}")
            error_count += 1
    
    # 输出测试总结
    print("\n=== 测试总结 ===")
    print(f"总函数数: {len(functions_to_test)}")
    print(f"成功数: {success_count}")
    print(f"失败数: {error_count}")
    
    if error_count == 0:
        print("✅ 所有测试通过！content_templates.py 模块工作正常。")
        return True
    else:
        print("❌ 有测试失败，请检查并修复错误。")
        return False

if __name__ == '__main__':
    success = test_all_templates()
    # 如果测试失败，返回非零退出码
    sys.exit(0 if success else 1)