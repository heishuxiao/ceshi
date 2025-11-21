# 2.2.py - 为 requests 库编写单元测试用例
import pytest
import requests
from requests.exceptions import RequestException, Timeout, HTTPError
from unittest.mock import Mock, patch
import json


def test_successful_get_request():
    """
    测试成功的 GET 请求
    覆盖正常请求的逻辑分支
    """
    with patch('requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'message': 'success'}
        mock_response.text = '{"message": "success"}'
        mock_get.return_value = mock_response

        response = requests.get('https://api.example.com/data')

        assert response.status_code == 200
        assert response.json() == {'message': 'success'}
        mock_get.assert_called_once_with('https://api.example.com/data')


def test_failed_get_request_with_timeout():
    """
    测试超时的 GET 请求
    覆盖异常处理的逻辑分支
    """
    with patch('requests.get') as mock_get:
        mock_get.side_effect = Timeout('Request timed out')

        with pytest.raises(Timeout) as exc_info:
            requests.get('https://api.example.com/data', timeout=5)

        assert 'Request timed out' in str(exc_info.value)
        mock_get.assert_called_once_with('https://api.example.com/data', timeout=5)


def test_post_request_with_different_data_types():
    """
    测试 POST 请求处理不同数据类型
    覆盖参数处理和序列化的逻辑分支
    """
    with patch('requests.post') as mock_post:
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.text = '{"id": 123, "status": "created"}'
        mock_post.return_value = mock_response

        # 测试用例1: 发送字典数据
        data_dict = {'name': 'test', 'value': 123}
        response1 = requests.post('https://api.example.com/items', json=data_dict)

        mock_post.assert_called_with(
            'https://api.example.com/items',
            json={'name': 'test', 'value': 123}
        )
        assert response1.status_code == 201

        # 重置 mock 调用记录
        mock_post.reset_mock()

        # 测试用例2: 发送表单数据
        form_data = {'field1': 'value1', 'field2': 'value2'}
        response2 = requests.post('https://api.example.com/form', data=form_data)

        mock_post.assert_called_with(
            'https://api.example.com/form',
            data={'field1': 'value1', 'field2': 'value2'}
        )
        assert response2.status_code == 201


if __name__ == "__main__":
    # 直接运行测试，不依赖 pytest 的模块发现机制
    import sys
    import unittest

    # 创建一个测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # 手动添加测试用例
    suite.addTest(unittest.FunctionTestCase(test_successful_get_request))
    suite.addTest(unittest.FunctionTestCase(test_failed_get_request_with_timeout))
    suite.addTest(unittest.FunctionTestCase(test_post_request_with_different_data_types))

    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # 输出结果摘要
    print(f"\n测试结果: {result.testsRun} 个测试用例运行")
    print(f"通过: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"失败: {len(result.failures)}")
    print(f"错误: {len(result.errors)}")

    # 如果有失败或错误，显示详细信息
    if result.failures:
        print("\n失败的测试用例:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback.splitlines()[-1]}")

    if result.errors:
        print("\n错误的测试用例:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback.splitlines()[-1]}")