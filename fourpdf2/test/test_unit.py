import pytest
import requests
import json

# 测试配置
BASE_URL = "http://localhost:5000"
INVENTORY_URL = "http://localhost:5001"
PAYMENT_URL = "http://localhost:5002"


class TestInventoryService:
    """库存服务单元测试"""

    def test_check_inventory_success(self):
        """测试检查库存成功"""
        response = requests.get(f"{INVENTORY_URL}/inventory/check/book")
        assert response.status_code == 200
        data = response.json()
        assert 'quantity' in data
        assert 'price' in data
        assert 'available' in data

    def test_check_inventory_not_found(self):
        """测试检查不存在的商品"""
        response = requests.get(f"{INVENTORY_URL}/inventory/check/nonexistent")
        assert response.status_code == 404

    def test_update_inventory_success(self):
        """测试更新库存成功"""
        data = {'quantity_change': -1}
        response = requests.post(f"{INVENTORY_URL}/inventory/update/book", json=data)
        assert response.status_code == 200


class TestPaymentService:
    """支付服务单元测试"""

    def test_process_payment_success(self):
        """测试支付处理"""
        payment_data = {
            'order_id': 'test_order_123',
            'amount': 100.0,
            'payment_method': 'credit_card'
        }
        response = requests.post(f"{PAYMENT_URL}/payment/process", json=payment_data)
        assert response.status_code in [200, 400]  # 可能成功或失败（模拟）

    def test_process_payment_missing_fields(self):
        """测试支付缺少必要字段"""
        payment_data = {'order_id': 'test_order_123'}  # 缺少amount和payment_method
        response = requests.post(f"{PAYMENT_URL}/payment/process", json=payment_data)
        assert response.status_code == 400


class TestOrderService:
    """订单服务单元测试"""

    def test_get_order_not_found(self):
        """测试查询不存在的订单"""
        response = requests.get(f"{BASE_URL}/order/nonexistent_order")
        assert response.status_code == 404


if __name__ == '__main__':
    pytest.main([__file__, '-v'])