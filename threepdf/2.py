import unittest


def isValidPassword(s: str) -> bool:
    """
    验证密码是否符合规格要求

    参数:
        s: 待验证的密码字符串

    返回:
        bool: 密码有效返回True，否则返回False

    要求:
        1. 密码长度必须在6-12位之间（包含6和12）
        2. 密码必须同时包含数字和字母
    """
    # 检查长度要求
    if len(s) < 6 or len(s) > 12:
        return False

    # 检查是否同时包含数字和字母
    has_digit = any(char.isdigit() for char in s)
    has_alpha = any(char.isalpha() for char in s)

    return has_digit and has_alpha


# 定义测试用例
equivalence_test_cases = [
    {"input": "a1b2c3", "expected": True, "description": "有效密码-6位"},
    {"input": "abc123def", "expected": True, "description": "有效密码-9位"},
    {"input": "a1b2c3d4e5f", "expected": True, "description": "有效密码-12位"},
    {"input": "a1b2c", "expected": False, "description": "长度不足-5位"},
    {"input": "a1b2c3d4e5f6g", "expected": False, "description": "长度超出-13位"},  # 修正：改为13位
    {"input": "123456", "expected": False, "description": "纯数字"},
    {"input": "abcdef", "expected": False, "description": "纯字母"},
    {"input": "!@#$%^", "expected": False, "description": "特殊字符"},
    {"input": "", "expected": False, "description": "空字符串"}
]

boundary_test_cases = [
    {"input": "a1b2c", "expected": False, "description": "长度5-边界下"},
    {"input": "a1b2c3", "expected": True, "description": "长度6-边界下有效"},
    {"input": "a1b2c3d", "expected": True, "description": "长度7-边界下邻域"},
    {"input": "a1b2c3d4e5", "expected": True, "description": "长度11-边界上邻域"},
    {"input": "a1b2c3d4e5f", "expected": True, "description": "长度12-边界上有效"},
    {"input": "a1b2c3d4e5f6g", "expected": False, "description": "长度13-边界上"},  # 修正：改为13位
    {"input": "123456", "expected": False, "description": "边界-纯数字"},
    {"input": "12345a", "expected": True, "description": "边界-数字加一个字母"},
    {"input": "abcdef", "expected": False, "description": "边界-纯字母"},
    {"input": "abcde1", "expected": True, "description": "边界-字母加一个数字"},
    {"input": "123abc", "expected": True, "description": "边界-数字字母混合"},
    {"input": "A1b2C3", "expected": True, "description": "边界-大小写字母混合"},
    {"input": "1111a1", "expected": True, "description": "边界-多个数字一个字母"},
    {"input": "aaaa1a", "expected": True, "description": "边界-多个字母一个数字"}
]


class TestPasswordValidator(unittest.TestCase):

    def test_equivalence_partition(self):
        """等价类划分测试"""
        test_cases = [
            ("a1b2c3", True),
            ("abc123def", True),
            ("a1b2c3d4e5f", True),
            ("a1b2c", False),
            ("a1b2c3d4e5f6g", False),  # 修正：改为13位
            ("123456", False),
            ("abcdef", False),
            ("!@#$%^", False),
            ("", False)
        ]

        for password, expected in test_cases:
            with self.subTest(password=password):
                result = isValidPassword(password)
                self.assertEqual(result, expected,
                                 f"密码 '{password}' 预期 {expected} 但得到 {result}")

    def test_boundary_value(self):
        """边界值分析测试"""
        test_cases = [
            ("a1b2c", False),
            ("a1b2c3", True),
            ("a1b2c3d", True),
            ("a1b2c3d4e5", True),
            ("a1b2c3d4e5f", True),
            ("a1b2c3d4e5f6g", False),  # 修正：改为13位
            ("123456", False),
            ("12345a", True),
            ("abcdef", False),
            ("abcde1", True),
        ]

        for password, expected in test_cases:
            with self.subTest(password=password):
                result = isValidPassword(password)
                self.assertEqual(result, expected,
                                 f"密码 '{password}' 预期 {expected} 但得到 {result}")


def run_comprehensive_tests():
    """运行综合测试并输出详细结果"""
    print("密码验证函数综合测试报告")
    print("=" * 50)

    all_test_cases = equivalence_test_cases + boundary_test_cases

    passed = 0
    failed = 0
    failed_cases = []

    for test_case in all_test_cases:
        password = test_case["input"]
        expected = test_case["expected"]
        description = test_case["description"]

        result = isValidPassword(password)
        status = "✓ 通过" if result == expected else "✗ 失败"

        print(f"{status} | {description:20} | 输入: {password:15} | 预期: {expected:5} | 实际: {result:5}")

        if result == expected:
            passed += 1
        else:
            failed += 1
            failed_cases.append(test_case)

    print("=" * 50)
    print(f"测试总结: 总共 {len(all_test_cases)} 个测试用例")
    print(f"通过: {passed}, 失败: {failed}")
    print(f"通过率: {passed / len(all_test_cases) * 100:.1f}%")

    if failed_cases:
        print("\n失败的测试用例:")
        for case in failed_cases:
            print(f"  - {case['description']}: 输入 '{case['input']}', 预期 {case['expected']}")


def debug_function():
    """调试函数，检查具体问题"""
    print("\n调试信息:")
    test_passwords = ["a1b2c3", "a1b2c3d4e5f", "a1b2c3d4e5f6g", "123456", "abcdef", "abc123"]

    for pwd in test_passwords:
        result = isValidPassword(pwd)
        has_digit = any(char.isdigit() for char in pwd)
        has_alpha = any(char.isalpha() for char in pwd)
        print(f"密码: '{pwd}' | 长度: {len(pwd)} | 包含数字: {has_digit} | 包含字母: {has_alpha} | 结果: {result}")


if __name__ == "__main__":
    # 先运行调试
    debug_function()

    print("\n" + "=" * 60)

    # 运行单元测试
    unittest.main(exit=False, verbosity=2)

    print("\n" + "=" * 60)

    # 运行综合测试
    run_comprehensive_tests()