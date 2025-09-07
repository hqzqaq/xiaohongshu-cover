#!/usr/bin/env python3
"""
测试跨行关键词高亮功能
"""

import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from xiaohongshu_cover_generator.__main__ import generate_cover_image

def test_crossline_highlight():
    """测试跨行关键词高亮功能"""
    print("测试跨行关键词高亮功能...")
    
    # 测试用例 - 专门设计会跨行的关键词
    test_cases = [
        {
            "title": "美食探店这家店真的太好吃了！",
            "highlight_keywords": ["美食探店", "太好吃了"],
            "description": "原问题复现 - 太好吃了可能跨行",
            "file": "crossline_test_1.png"
        },
        {
            "title": "春日穿搭分享｜这样搭配超级显瘦又时尚",
            "highlight_keywords": ["春日穿搭", "超级显瘦"],
            "description": "长标题测试 - 超级显瘦可能跨行",
            "file": "crossline_test_2.png"
        },
        {
            "title": "旅行攻略｜云南大理洱海必去的十个绝美景点推荐",
            "highlight_keywords": ["旅行攻略", "绝美景点"],
            "description": "超长标题测试 - 绝美景点必定跨行",
            "file": "crossline_test_3.png"
        },
        {
            "title": "护肤心得分享｜敏感肌也能用的平价好物清单",
            "highlight_keywords": ["护肤心得", "平价好物"],
            "description": "中等长度测试 - 平价好物可能跨行",
            "file": "crossline_test_4.png"
        },
        {
            "title": "减肥日记｜一个月瘦十斤的健康减肥方法大公开",
            "highlight_keywords": ["减肥日记", "健康减肥方法"],
            "description": "长关键词测试 - 健康减肥方法必定跨行",
            "file": "crossline_test_5.png"
        }
    ]
    
    success_count = 0
    
    for i, test_case in enumerate(test_cases, 1):
        try:
            print(f"\n测试用例 {i}: {test_case['description']}")
            print(f"标题: {test_case['title']}")
            print(f"高亮关键词: {test_case['highlight_keywords']}")
            
            # 生成图片
            result = generate_cover_image(
                title=test_case["title"],
                style="xiaohongshu",
                highlight_keywords=test_case["highlight_keywords"],
                highlight_color="#FF6B6B",
                file_path=test_case["file"]
            )
            
            print(f"✅ 成功生成: {test_case['file']}")
            success_count += 1
            
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            import traceback
            traceback.print_exc()
    
    print(f"\n🎉 跨行高亮测试完成！成功: {success_count}/{len(test_cases)}")
    return success_count == len(test_cases)

def test_highlight_mapping():
    """测试高亮映射功能"""
    print("\n测试高亮映射功能...")
    
    from xiaohongshu_cover_generator.__main__ import _create_highlight_map
    
    test_cases = [
        {
            "text": "美食探店这家店真的太好吃了！",
            "keywords": ["美食探店", "太好吃了"],
            "expected_highlights": {
                0: "highlight_0", 1: "highlight_0", 2: "highlight_0", 3: "highlight_0",  # 美食探店
                11: "highlight_1", 12: "highlight_1", 13: "highlight_1", 14: "highlight_1"  # 太好吃了
            }
        },
        {
            "text": "春日穿搭分享",
            "keywords": ["春日穿搭"],
            "expected_highlights": {
                0: "highlight_0", 1: "highlight_0", 2: "highlight_0", 3: "highlight_0"  # 春日穿搭
            }
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        try:
            print(f"\n映射测试 {i}: {test_case['text']}")
            
            highlight_map = _create_highlight_map(test_case["text"], test_case["keywords"])
            
            print(f"生成的高亮映射: {highlight_map}")
            
            # 验证关键位置是否正确高亮
            success = True
            for pos, expected_group in test_case["expected_highlights"].items():
                if pos not in highlight_map:
                    print(f"❌ 位置 {pos} 应该高亮但未标记")
                    success = False
                elif highlight_map[pos] != expected_group:
                    print(f"❌ 位置 {pos} 高亮组错误: 期望 {expected_group}, 实际 {highlight_map[pos]}")
                    success = False
            
            if success:
                print("✅ 高亮映射正确")
            else:
                print("❌ 高亮映射有误")
                
        except Exception as e:
            print(f"❌ 映射测试失败: {e}")
            import traceback
            traceback.print_exc()

def test_edge_cases():
    """测试边界情况"""
    print("\n测试边界情况...")
    
    edge_cases = [
        {
            "title": "重复关键词重复关键词测试",
            "highlight_keywords": ["重复关键词"],
            "description": "重复关键词测试",
            "file": "edge_case_1.png"
        },
        {
            "title": "ABCABCABC",
            "highlight_keywords": ["ABC"],
            "description": "重叠关键词测试",
            "file": "edge_case_2.png"
        },
        {
            "title": "单字高亮测试",
            "highlight_keywords": ["字"],
            "description": "单字符高亮",
            "file": "edge_case_3.png"
        }
    ]
    
    for i, test_case in enumerate(edge_cases, 1):
        try:
            print(f"\n边界测试 {i}: {test_case['description']}")
            
            result = generate_cover_image(
                title=test_case["title"],
                style="xiaohongshu",
                highlight_keywords=test_case["highlight_keywords"],
                file_path=test_case["file"]
            )
            
            print(f"✅ 成功生成: {test_case['file']}")
            
        except Exception as e:
            print(f"❌ 边界测试失败: {e}")

if __name__ == "__main__":
    print("=" * 70)
    print("跨行关键词高亮功能测试")
    print("=" * 70)
    
    # 运行所有测试
    main_success = test_crossline_highlight()
    test_highlight_mapping()
    test_edge_cases()
    
    print("\n" + "=" * 70)
    print("测试总结:")
    print(f"跨行高亮功能测试: {'通过' if main_success else '失败'}")
    print("请查看生成的图片文件验证跨行高亮效果")
    print("特别关注关键词是否在跨行时仍能正确高亮")
    print("=" * 70)
    
    sys.exit(0 if main_success else 1)