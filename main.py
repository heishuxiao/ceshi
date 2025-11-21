# # test_student_grades.py
# import pytest
# import sys
# import os
#
# # 添加源文件路径
# sys.path.append(os.path.dirname(__file__))
# from student_grades import calculate_average, get_grade_level, validate_student_data, find_top_student
#
#
# class TestCalculateAverage:
#     """测试成绩平均值计算功能"""
#
#     def test_normal_grades(self):
#         """测试用例1：计算正常成绩平均值"""
#         print("\n=== 测试用例1：计算正常成绩平均值 ===")
#         grades = [85, 90, 78, 92, 88]
#         expected = (85 + 90 + 78 + 92 + 88) / 5
#         result = calculate_average(grades)
#
#         print(f"输入: {grades}")
#         print(f"预期输出: {expected}")
#         print(f"实际输出: {result}")
#
#         assert result == expected
#         print("✅ 测试通过: 正常成绩计算正确")
#         return {
#             "测试用例": "计算正常成绩平均值",
#             "输入参数": grades,
#             "预期输出": expected,
#             "实际输出": result,
#             "测试结果": "通过"
#         }
#
#     def test_empty_grades(self):
#         """测试用例2：计算空成绩列表平均值"""
#         print("\n=== 测试用例2：计算空成绩列表平均值 ===")
#         grades = []
#
#         print(f"输入: {grades}")
#         print("预期输出: 抛出ZeroDivisionError异常")
#
#         try:
#             result = calculate_average(grades)
#             print(f"实际输出: {result}")
#             print("❌ 测试失败: 预期抛出异常但未抛出")
#             return {
#                 "测试用例": "计算空成绩列表平均值",
#                 "输入参数": grades,
#                 "预期输出": "ZeroDivisionError",
#                 "实际输出": result,
#                 "测试结果": "失败",
#                 "缺陷分析": "缺陷1：未处理空列表情况，导致除零错误"
#             }
#         except ZeroDivisionError as e:
#             print(f"实际输出: 抛出 {type(e).__name__}: {e}")
#             print("⚠️ 测试暴露缺陷: 成功捕获除零错误")
#             return {
#                 "测试用例": "计算空成绩列表平均值",
#                 "输入参数": grades,
#                 "预期输出": "ZeroDivisionError",
#                 "实际输出": "ZeroDivisionError",
#                 "测试结果": "暴露缺陷",
#                 "缺陷分析": "缺陷1：未处理空列表情况，导致除零错误"
#             }
#
#
# class TestGradeLevel:
#     """测试成绩等级判定功能"""
#
#     def test_boundary_value_89(self):
#         """测试用例3：边界分数等级判定"""
#         print("\n=== 测试用例3：边界分数等级判定 ===")
#         score = 89
#         expected = "B"
#         result = get_grade_level(score)
#
#         print(f"输入: {score}")
#         print(f"预期输出: '{expected}'")
#         print(f"实际输出: '{result}'")
#
#         assert result == expected
#         print("✅ 测试通过: 边界分数等级判定正确")
#         return {
#             "测试用例": "边界分数等级判定",
#             "输入参数": score,
#             "预期输出": expected,
#             "实际输出": result,
#             "测试结果": "通过"
#         }
#
#     def test_invalid_negative_score(self):
#         """测试用例4：无效分数等级判定"""
#         print("\n=== 测试用例4：无效分数等级判定 ===")
#         score = -5
#         expected = "ValueError"  # 期望抛出异常
#
#         print(f"输入: {score}")
#         print(f"预期输出: 抛出ValueError异常")
#
#         try:
#             result = get_grade_level(score)
#             print(f"实际输出: '{result}'")
#             print("❌ 测试失败: 预期抛出异常但未抛出")
#             return {
#                 "测试用例": "无效分数等级判定",
#                 "输入参数": score,
#                 "预期输出": "ValueError",
#                 "实际输出": result,
#                 "测试结果": "失败",
#                 "缺陷分析": "缺陷2：未验证输入分数有效性，允许无效负数输入"
#             }
#         except ValueError as e:
#             print(f"实际输出: 抛出 {type(e).__name__}: {e}")
#             print("✅ 测试通过: 正确抛出异常")
#             return {
#                 "测试用例": "无效分数等级判定",
#                 "输入参数": score,
#                 "预期输出": "ValueError",
#                 "实际输出": "ValueError",
#                 "测试结果": "通过"
#             }
#         except Exception as e:
#             print(f"实际输出: 抛出 {type(e).__name__}: {e}")
#             print("⚠️ 测试暴露缺陷: 抛出异常但类型不正确")
#             return {
#                 "测试用例": "无效分数等级判定",
#                 "输入参数": score,
#                 "预期输出": "ValueError",
#                 "实际输出": type(e).__name__,
#                 "测试结果": "暴露缺陷",
#                 "缺陷分析": "缺陷2：未验证输入分数有效性，且异常处理不准确"
#             }
#
#
# class TestStudentValidation:
#     """测试学生数据验证功能"""
#
#     def test_valid_student_data(self):
#         """测试用例5：验证完整学生数据"""
#         print("\n=== 测试用例5：验证完整学生数据 ===")
#         student = {'id': '001', 'name': '张三', 'grades': [85, 90, 78]}
#         expected = True
#         result = validate_student_data(student)
#
#         print(f"输入: {student}")
#         print(f"预期输出: {expected}")
#         print(f"实际输出: {result}")
#
#         assert result == expected
#         print("✅ 测试通过: 有效数据验证正确")
#         return {
#             "测试用例": "验证完整学生数据",
#             "输入参数": student,
#             "预期输出": expected,
#             "实际输出": result,
#             "测试结果": "通过"
#         }
#
#     def test_empty_fields_validation(self):
#         """测试用例6：验证含空字段的学生数据"""
#         print("\n=== 测试用例6：验证含空字段的学生数据 ===")
#         student = {'id': '', 'name': ' ', 'grades': []}
#         expected = False  # 应该拒绝空字段
#         result = validate_student_data(student)
#
#         print(f"输入: {student}")
#         print(f"预期输出: {expected}")
#         print(f"实际输出: {result}")
#
#         if result == expected:
#             print("✅ 测试通过: 空字段数据验证正确")
#             return {
#                 "测试用例": "验证含空字段的学生数据",
#                 "输入参数": student,
#                 "预期输出": expected,
#                 "实际输出": result,
#                 "测试结果": "通过"
#             }
#         else:
#             print("⚠️ 测试暴露缺陷: 空字段数据被错误接受")
#             return {
#                 "测试用例": "验证含空字段的学生数据",
#                 "输入参数": student,
#                 "预期输出": expected,
#                 "实际输出": result,
#                 "测试结果": "暴露缺陷",
#                 "缺陷分析": "缺陷3：数据验证不充分，未检查字段内容有效性"
#             }
#
#
# def generate_test_report(test_results):
#     """生成测试报告"""
#     print("\n" + "=" * 80)
#     print("学生成绩管理系统测试报告")
#     print("=" * 80)
#
#     total_tests = len(test_results)
#     passed_tests = sum(1 for r in test_results if r["测试结果"] == "通过")
#     failed_tests = sum(1 for r in test_results if r["测试结果"] == "失败")
#     defect_tests = sum(1 for r in test_results if r["测试结果"] == "暴露缺陷")
#
#     print(f"\n测试统计:")
#     print(f"  总测试用例: {total_tests}")
#     print(f"  通过用例: {passed_tests}")
#     print(f"  失败用例: {failed_tests}")
#     print(f"  暴露缺陷: {defect_tests}")
#
#     print(f"\n详细测试结果:")
#     for i, result in enumerate(test_results, 1):
#         status_icon = "✅" if result["测试结果"] == "通过" else "❌" if result["测试结果"] == "失败" else "⚠️"
#         print(f"{i}. {status_icon} {result['测试用例']}: {result['测试结果']}")
#         if "缺陷分析" in result:
#             print(f"   缺陷分析: {result['缺陷分析']}")
#
#     # 缺陷汇总
#     defects = [r for r in test_results if "缺陷分析" in r]
#     if defects:
#         print(f"\n发现的缺陷汇总:")
#         for i, defect in enumerate(defects, 1):
#             print(f"{i}. {defect['缺陷分析']}")
#
#
# def main():
#     """主测试函数"""
#     print("开始执行学生成绩管理系统测试...")
#
#     test_results = []
#
#     # 执行测试用例
#     test_calc = TestCalculateAverage()
#     test_level = TestGradeLevel()
#     test_valid = TestStudentValidation()
#
#     # 测试用例1
#     result1 = test_calc.test_normal_grades()
#     test_results.append(result1)
#
#     # 测试用例2
#     result2 = test_calc.test_empty_grades()
#     test_results.append(result2)
#
#     # 测试用例3
#     result3 = test_level.test_boundary_value_89()
#     test_results.append(result3)
#
#     # 测试用例4
#     result4 = test_level.test_invalid_negative_score()
#     test_results.append(result4)
#
#     # 测试用例5
#     result5 = test_valid.test_valid_student_data()
#     test_results.append(result5)
#
#     # 测试用例6
#     result6 = test_valid.test_empty_fields_validation()
#     test_results.append(result6)
#
#     # 生成测试报告
#     generate_test_report(test_results)
#
#     return test_results
#
#
# if __name__ == "__main__":
#     test_results = main()


import pytest
from main import divide, find_max, get_item


class TestMathFunctions:
    """测试数学相关函数"""

    def test_divide_normal(self):
        """测试正常除法"""
        assert divide(10, 2) == 5.0
        assert divide(0, 5) == 0.0

    def test_divide_by_zero(self):
        """测试除零异常"""
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)

    def test_find_max_positive(self):
        """测试正数列表找最大值"""
        assert find_max([1, 5, 3, 9, 2]) == 9

    def test_find_max_negative(self):
        """测试负数列表找最大值"""
        assert find_max([-1, -5, -3, -9]) == -1

    def test_find_max_empty(self):
        """测试空列表"""
        with pytest.raises(ValueError):
            find_max([])


class TestListFunctions:
    """测试列表相关函数"""

    def test_get_item_valid(self):
        """测试有效索引访问"""
        assert get_item([1, 2, 3], 1) == 2
        assert get_item([1, 2, 3], -1) == 3

    def test_get_item_invalid(self):
        """测试无效索引访问"""
        with pytest.raises(IndexError):
            get_item([1, 2, 3], 5)

    def test_get_item_empty(self):
        """测试空列表访问"""
        with pytest.raises(IndexError):
            get_item([], 0)


# 参数化测试示例
@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5.0),
    (0, 5, 0.0),
    (-10, 2, -5.0),
])
def test_divide_parametrized(a, b, expected):
    """参数化除法测试"""
    assert divide(a, b) == expected