from locust import HttpUser, task, between
import random
import flask


class OrderUser(HttpUser):
    # 用户等待时间在1-3秒之间
    wait_time = between(1, 3)

    @task(3)  # 权重为3，执行频率更高
    def place_order_normal(self):
        """正常下单"""
        order_data = {
            "item": "book",
            "qty": random.randint(1, 3)
        }
        with self.client.post("/order",
                              json=order_data,
                              catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            elif response.status_code == 400:
                # 库存不足等情况也视为正常业务逻辑
                if "库存不足" in response.text or "不存在的商品" in response.text:
                    response.success()
                else:
                    response.failure(f"业务异常: {response.text}")
            else:
                response.failure(f"HTTP错误: {response.status_code}")

    @task(1)  # 权重为1，执行频率较低
    def place_order_edge_cases(self):
        """边界情况测试"""
        test_cases = [
            {"item": "book", "qty": 0},  # 数量为0
            {"item": "pen", "qty": 1},  # 不存在的商品
            {"item": "book", "qty": 100}  # 大量购买
        ]

        order_data = random.choice(test_cases)
        self.client.post("/order", json=order_data)

    def on_start(self):
        """用户启动时执行"""
        print("模拟用户开始操作...")


