from flask import Flask, jsonify, request

app_inventory = Flask(__name__)

# 模拟库存数据
inventory = {
    "book": {"quantity": 10, "price": 29.99},
    "pen": {"quantity": 50, "price": 5.99},
    "notebook": {"quantity": 20, "price": 15.99}
}


@app_inventory.route('/inventory/check/<item_id>', methods=['GET'])
def check_inventory(item_id):
    """检查商品库存"""
    if item_id not in inventory:
        return jsonify({"error": "商品不存在"}), 404

    item = inventory[item_id]
    return jsonify({
        "item_id": item_id,
        "quantity": item["quantity"],
        "price": item["price"],
        "available": item["quantity"] > 0
    })


@app_inventory.route('/inventory/update/<item_id>', methods=['POST'])
def update_inventory(item_id):
    """更新商品库存"""
    data = request.json
    quantity_change = data.get('quantity_change', 0)

    if item_id not in inventory:
        return jsonify({"error": "商品不存在"}), 404

    new_quantity = inventory[item_id]["quantity"] + quantity_change
    if new_quantity < 0:
        return jsonify({"error": "库存不足"}), 400

    inventory[item_id]["quantity"] = new_quantity
    return jsonify({
        "item_id": item_id,
        "new_quantity": new_quantity,
        "message": "库存更新成功"
    })


if __name__ == '__main__':
    app_inventory.run(port=5001, debug=True)