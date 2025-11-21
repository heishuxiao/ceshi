from flask import Flask, jsonify, request
import requests
import random

app = Flask(__name__)

# 服务配置
INVENTORY_SERVICE = "http://localhost:5001"
PAYMENT_SERVICE = "http://localhost:5002"

# 订单存储（内存中）
orders = {}


@app.route('/order/create', methods=['POST'])
def create_order():
    """创建订单"""
    data = request.json

    # 验证必要字段
    required_fields = ['user_id', 'items']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"缺少必要字段: {field}"}), 400

    # 生成订单ID
    order_id = f"order_{random.randint(1000, 9999)}"

    # 1. 检查库存
    total_amount = 0
    for item in data['items']:
        item_id = item.get('item_id')
        quantity = item.get('quantity', 1)

        # 调用库存服务检查库存
        inventory_response = requests.get(f"{INVENTORY_SERVICE}/inventory/check/{item_id}")
        if inventory_response.status_code != 200:
            return jsonify({"error": f"商品 {item_id} 库存检查失败"}), 400

        inventory_data = inventory_response.json()
        if not inventory_data.get('available', False) or inventory_data['quantity'] < quantity:
            return jsonify({"error": f"商品 {item_id} 库存不足"}), 400

        total_amount += inventory_data['price'] * quantity

    # 2. 处理支付
    payment_data = {
        'order_id': order_id,
        'amount': total_amount,
        'payment_method': data.get('payment_method', 'credit_card')
    }

    payment_response = requests.post(f"{PAYMENT_SERVICE}/payment/process", json=payment_data)
    if payment_response.status_code != 200:
        return jsonify({"error": "支付失败", "details": payment_response.json()}), 400

    payment_result = payment_response.json()

    # 3. 扣减库存
    for item in data['items']:
        item_id = item.get('item_id')
        quantity = item.get('quantity', 1)

        update_data = {'quantity_change': -quantity}
        requests.post(f"{INVENTORY_SERVICE}/inventory/update/{item_id}", json=update_data)

    # 保存订单信息
    orders[order_id] = {
        'order_id': order_id,
        'user_id': data['user_id'],
        'items': data['items'],
        'total_amount': total_amount,
        'payment_status': payment_result['status'],
        'payment_id': payment_result['payment_id']
    }

    return jsonify({
        "order_id": order_id,
        "total_amount": total_amount,
        "payment_status": payment_result['status'],
        "payment_id": payment_result['payment_id'],
        "message": "订单创建成功"
    })


@app.route('/order/<order_id>', methods=['GET'])
def get_order(order_id):
    """查询订单信息"""
    if order_id not in orders:
        return jsonify({"error": "订单不存在"}), 404

    return jsonify(orders[order_id])


if __name__ == '__main__':
    app.run(port=5000, debug=True)