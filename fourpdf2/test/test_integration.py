import pytest
import requests
import time
import json

# 服务地址
ORDER_SERVICE = "http://localhost:5000"
INVENTORY_SERVICE = "http://localhost:5001"
PAYMENT_SERVICE = "http://localhost:5002"


def wait_for_services():
    """等待服务启动"""
    services = [ORDER_SERVICE, INVENTORY_SERVICE, PAYMENT_SERVICE]
    for service in services:
        for i in range(30):  # 最多等待30秒
            try:
                response = requests.get(service)
                if response.status_code < 500:
                    break
            except:
                pass
            time.sleep(1)


class TestOrderSystemIntegration:
    """订单系统集成测试"""

    @classmethod
    def setup_class(cls):
        """测试类初始化"""
        wait_for_services()

    def test_complete_order_flow_success(self):
        """测试完整的订单流程成功"""
        # 创建订单数据
        order_data = {
            "user_id": "user_123",
            "items": [
                {"item_id": "book", "quantity": 1},
                {"item_id": "pen", "quantity": 2}
            ],
            "payment_method": "credit_card"
        }

        # 发送创建订单请求
        response = requests.post(f"{ORDER_SERVICE}/order/create", json=order_data)

        # 验证响应
        assert response.status_code == 200
        order_result = response.json()
        assert "order_id" in order_result
        assert "total_amount" in order_result
        assert order_result["total_amount"] > 0

        # 验证订单可查询
        order_id = order_result["order_id"]
        order_response = requests.get(f"{ORDER_SERVICE}/order/{order_id}")
        assert order_response.status_code == 200
        order_details = order_response.json()
        assert order_details["order_id"] == order_id
        assert order_details["user_id"] == "user_123"

    def test_order_insufficient_inventory(self):
        """测试库存不足的情况"""
        # 尝试订购大量商品
        order_data = {
            "user_id": "user_456",
            "items": [
                {"item_id": "book", "quantity": 1000}  # 库存不足
            ]
        }

        response = requests.post(f"{ORDER_SERVICE}/order/create", json=order_data)
        assert response.status_code == 400
        error_data = response.json()
        assert "库存不足" in error_data.get("error", "")

    def test_order_invalid_item(self):
        """测试订购不存在的商品"""
        order_data = {
            "user_id": "user_789",
            "items": [
                {"item_id": "nonexistent_item", "quantity": 1}
            ]
        }

        response = requests.post(f"{ORDER_SERVICE}/order/create", json=order_data)
        assert response.status_code == 400

    def test_order_missing_required_fields(self):
        """测试缺少必要字段"""
        # 缺少user_id
        order_data = {
            "items": [
                {"item_id": "book", "quantity": 1}
            ]
        }

        response = requests.post(f"{ORDER_SERVICE}/order/create", json=order_data)
        assert response.status_code == 400

    def test_modified_interface_parameter_detection(self):
        """课堂练习：修改接口参数检测异常"""
        # 修改库存服务接口参数（模拟学生修改）
        modified_inventory_data = {
            "item_id": "book",
            "quantity": "invalid_quantity"  # 错误的参数类型
        }

        # 这个调用应该被集成测试发现异常
        response = requests.post(
            f"{ORDER_SERVICE}/order/create",
            json={
                "user_id": "test_user",
                "items": [modified_inventory_data]
            }
        )

        # 验证系统能正确处理异常参数
        assert response.status_code == 400

    def test_payment_failure_scenario(self):
        """测试支付失败场景"""
        # 多次尝试直到遇到支付失败（由于支付服务有10%失败率）
        for attempt in range(10):
            order_data = {
                "user_id": f"user_payment_test_{attempt}",
                "items": [{"item_id": "notebook", "quantity": 1}]
            }

            response = requests.post(f"{ORDER_SERVICE}/order/create", json=order_data)

            if response.status_code == 400 and "支付失败" in response.json().get("error", ""):
                # 成功触发了支付失败场景
                error_data = response.json()
                assert "支付失败" in error_data.get("error", "")
                break
        else:
            pytest.skip("在10次尝试中未触发支付失败场景")


def test_service_health():
    """测试所有服务健康状态"""
    services = [
        (ORDER_SERVICE, "订单服务"),
        (INVENTORY_SERVICE, "库存服务"),
        (PAYMENT_SERVICE, "支付服务")
    ]

    for service_url, service_name in services:
        try:
            response = requests.get(service_url)
            assert response.status_code != 500, f"{service_name} 服务异常"
        except requests.exceptions.ConnectionError:
            pytest.fail(f"{service_name} 服务未启动")


if __name__ == '__main__':
    pytest.main([__file__, '-v'])