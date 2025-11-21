# test_requests_functions.py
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
    # 使用 mock 来模拟成功的响应
    with patch('requests.get') as mock_get:
        # 设置模拟响应
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'message': 'success'}
        mock_response.text = '{"message": "success"}'
        mock_get.return_value = mock_response

        # 执行请求
        response = requests.get('https://api.example.com/data')

        # 验证结果
        assert response.status_code == 200
        assert response.json() == {'message': 'success'}
        mock_get.assert_called_once_with('https://api.example.com/data')


def test_failed_get_request_with_timeout():
    """
    测试超时的 GET 请求
    覆盖异常处理的逻辑分支
    """
    # 使用 mock 来模拟超时异常
    with patch('requests.get') as mock_get:
        # 设置模拟超时异常
        mock_get.side_effect = Timeout('Request timed out')

        # 验证会抛出 Timeout 异常
        with pytest.raises(Timeout) as exc_info:
            requests.get('https://api.example.com/data', timeout=5)

        # 验证异常消息
        assert 'Request timed out' in str(exc_info.value)
        mock_get.assert_called_once_with('https://api.example.com/data', timeout=5)


def test_post_request_with_different_data_types():
    """
    测试 POST 请求处理不同数据类型
    覆盖参数处理和序列化的逻辑分支
    """
    with patch('requests.post') as mock_post:
        # 设置模拟响应
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.text = '{"id": 123, "status": "created"}'
        mock_post.return_value = mock_response

        # 测试用例1: 发送字典数据
        data_dict = {'name': 'test', 'value': 123}
        response1 = requests.post('https://api.example.com/items', json=data_dict)

        # 验证调用参数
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

        # 验证调用参数
        mock_post.assert_called_with(
            'https://api.example.com/form',
            data={'field1': 'value1', 'field2': 'value2'}
        )
        assert response2.status_code == 201


def test_response_status_code_handling():
    """
    测试不同状态码的处理
    覆盖状态码检查的逻辑分支
    """
    with patch('requests.get') as mock_get:
        # 测试用例1: 200 OK
        mock_response_200 = Mock()
        mock_response_200.status_code = 200
        mock_response_200.ok = True
        mock_response_200.raise_for_status.return_value = None
        mock_get.return_value = mock_response_200

        response_200 = requests.get('https://api.example.com/success')
        assert response_200.status_code == 200
        assert response_200.ok is True
        # 不应该抛出异常
        response_200.raise_for_status()

        # 测试用例2: 404 Not Found
        mock_response_404 = Mock()
        mock_response_404.status_code = 404
        mock_response_404.ok = False
        mock_response_404.raise_for_status.side_effect = HTTPError('404 Client Error')
        mock_get.return_value = mock_response_404

        response_404 = requests.get('https://api.example.com/not-found')
        assert response_404.status_code == 404
        assert response_404.ok is False

        # 验证会抛出 HTTPError
        with pytest.raises(HTTPError) as exc_info:
            response_404.raise_for_status()
        assert '404 Client Error' in str(exc_info.value)


def test_request_with_headers_and_auth():
    """
    测试带认证和自定义头部的请求
    覆盖认证和头部处理的逻辑分支
    """
    with patch('requests.get') as mock_get:
        # 设置模拟响应
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.headers = {'Content-Type': 'application/json'}
        mock_get.return_value = mock_response

        # 准备请求参数
        url = 'https://api.example.com/protected'
        headers = {
            'Authorization': 'Bearer token123',
            'User-Agent': 'MyApp/1.0',
            'Content-Type': 'application/json'
        }
        auth = ('username', 'password')

        # 执行请求
        response = requests.get(
            url,
            headers=headers,
            auth=auth,
            timeout=10
        )

        # 验证调用参数
        mock_get.assert_called_once_with(
            url,
            headers=headers,
            auth=auth,
            timeout=10
        )

        # 验证响应
        assert response.status_code == 200
        assert response.headers['Content-Type'] == 'application/json'


# 运行测试的代码
if __name__ == "__main__":
    # 安装 pytest 后可以使用以下命令运行测试:
    # pytest test_requests_functions.py -v

    # 或者直接运行这个文件
    pytest.main([__file__, "-v"])