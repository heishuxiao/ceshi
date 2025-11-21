import pytest
import sys
import os

# 添加源代码目录到Python路径
sys.path.append(os.path.dirname(__file__))

from main import divide, find_max, get_item


class TestDivideFunction:
    """测试除法函数"""

    def test_divide_normal_case(self):
        """测试正常除法运算"""
        print("测试正常除法：10 / 2")
        result = divide(10, 2)
        assert result == 5.0, f"预期5.0，实际得到{result}"

    def test_divide_by_zero(self):
        """测试除零异常 - 这个测试会暴露缺陷"""
        print("测试除零异常：10 / 0")
        try:
            result = divide(10, 0)
            assert False, "预期抛出ZeroDivisionError，但函数正常返回"
        except ZeroDivisionError as e:
            print(f"成功捕获除零异常：{e}")
            assert True

    def test_divide_zero_numerator(self):
        """测试分子为零的情况"""
        print("测试分子为零：0 / 5")
        result = divide(0, 5)
        assert result == 0.0, f"预期0.0，实际得到{result}"

    def test_divide_negative_numbers(self):
        """测试负数除法"""
        print("测试负数除法：-10 / 2")
        result = divide(-10, 2)
        assert result == -5.0, f"预期-5.0，实际得到{result}"


class TestFindMaxFunction:
    """测试查找最大值函数"""

    def test_find_max_positive_numbers(self):
        """测试正数列表"""
        print("测试正数列表：[1, 5, 3, 9, 2]")
        test_list = [1, 5, 3, 9, 2]
        result = find_max(test_list)
        assert result == 9, f"预期9，实际得到{result}"

    def test_find_max_negative_numbers(self):
        """测试负数列表 - 这个测试会暴露缺陷"""
        print("测试负数列表：[-1, -5, -3, -9]")
        test_list = [-1, -5, -3, -9]
        result = find_max(test_list)
        expected = -1
        assert result == expected, f"缺陷暴露：预期{expected}，实际得到{result}。初始值0导致错误！"

    def test_find_max_single_element(self):
        """测试单元素列表"""
        print("测试单元素列表：[42]")
        test_list = [42]
        result = find_max(test_list)
        assert result == 42, f"预期42，实际得到{result}"

    def test_find_max_empty_list(self):
        """测试空列表 - 这个测试会暴露缺陷"""
        print("测试空列表：[]")
        test_list = []
        result = find_max(test_list)
        # 空列表应该返回0，但这是有问题的行为
        assert result == 0, f"空列表返回{result}，这暴露了设计缺陷"


class TestGetItemFunction:
    """测试获取列表元素函数"""

    def test_get_item_valid_index(self):
        """测试有效索引"""
        print("测试有效索引：[1, 2, 3]索引1")
        test_list = [1, 2, 3]
        result = get_item(test_list, 1)
        assert result == 2, f"预期2，实际得到{result}"

    def test_get_item_negative_index(self):
        """测试负索引"""
        print("测试负索引：[1, 2, 3]索引-1")
        test_list = [1, 2, 3]
        result = get_item(test_list, -1)
        assert result == 3, f"预期3，实际得到{result}"

    def test_get_item_index_out_of_range(self):
        """测试索引越界 - 这个测试会暴露缺陷"""
        print("测试索引越界：[1, 2, 3]索引5")
        test_list = [1, 2, 3]
        try:
            result = get_item(test_list, 5)
            assert False, "预期抛出IndexError，但函数正常返回"
        except IndexError as e:
            print(f"成功捕获索引越界异常：{e}")
            assert True

    def test_get_item_empty_list(self):
        """测试空列表访问 - 这个测试会暴露缺陷"""
        print("测试空列表访问：[]索引0")
        test_list = []
        try:
            result = get_item(test_list, 0)
            assert False, "预期抛出IndexError，但函数正常返回"
        except IndexError as e:
            print(f"成功捕获空列表访问异常：{e}")
            assert True


# 参数化测试示例
@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5.0),  # 正常情况
    (0, 5, 0.0),  # 分子为0
    (-10, 2, -5.0),  # 负数除法
    (7.5, 2.5, 3.0),  # 浮点数
])
def test_divide_parametrized(a, b, expected):
    """参数化除法测试"""
    print(f"参数化测试：{a} / {b} = {expected}")
    result = divide(a, b)
    assert result == expected, f"{a}/{b} 预期{expected}，实际得到{result}"


@pytest.mark.parametrize("test_list,expected", [
    ([1, 2, 3], 3),
    ([-1, -2, -3], 0),  # 这个会失败，暴露缺陷
    ([5], 5),
    ([10, 5, 8, 12, 3], 12),
])
def test_find_max_parametrized(test_list, expected):
    """参数化查找最大值测试"""
    print(f"参数化测试：在{test_list}中找最大值，预期{expected}")
    result = find_max(test_list)
    assert result == expected, f"在{test_list}中预期最大值{expected}，实际得到{result}"


# 特殊标记的测试
@pytest.mark.slow
def test_slow_operation():
    """标记为慢测试的示例"""
    import time
    time.sleep(2)  # 模拟耗时操作
    assert True


@pytest.mark.xfail(reason="已知缺陷：负数列表最大值计算错误")
def test_known_bug_negative_max():
    """标记预期会失败的测试"""
    result = find_max([-1, -2, -3])
    assert result == -1


# 夹具(Fixture)示例
@pytest.fixture
def sample_list():
    """提供测试用的样例列表"""
    return [1, 2, 3, 4, 5]


def test_with_fixture(sample_list):
    """使用夹具的测试"""
    print(f"使用夹具提供的列表：{sample_list}")
    result = find_max(sample_list)
    assert result == 5, f"预期5，实际得到{result}"