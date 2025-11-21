from flask import Flask, jsonify, request
import random

app_payment = Flask(__name__)


@app_payment.route('/payment/process', methods=['POST'])
def process_payment():
    """处理支付请求"""
    data = request.json

    required_fields = ['order_id', 'amount', 'payment_method']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"缺少必要字段: {field}"}), 400

    # 模拟支付处理（90%成功率）
    success = random.random() > 0.1

    if success:
        return jsonify({
            "payment_id": f"pay_{random.randint(1000, 9999)}",
            "order_id": data['order_id'],
            "status": "success",
            "amount": data['amount'],
            "message": "支付成功"
        })
    else:
        return jsonify({
            "payment_id": f"pay_{random.randint(1000, 9999)}",
            "order_id": data['order_id'],
            "status": "failed",
            "amount": data['amount'],
            "message": "支付失败，请重试"
        }), 400


@app_payment.route('/payment/status/<payment_id>', methods=['GET'])
def payment_status(payment_id):
    """查询支付状态"""
    # 模拟支付状态查询
    return jsonify({
        "payment_id": payment_id,
        "status": "success",
        "message": "支付已完成"
    })


if __name__ == '__main__':
    app_payment.run(port=5002, debug=True)