class InsufficientBalanceError(Exception):
    """自定义异常：余额不足"""
    pass


class InvalidAmountError(Exception):
    """自定义异常：无效金额"""
    pass


def transfer(accountA, accountB, amount):
    """
    转账函数

    Args:
        accountA: 转出账户，字典格式 {'account_id': 'A001', 'balance': 1000}
        accountB: 转入账户，字典格式 {'account_id': 'B001', 'balance': 500}
        amount: 转账金额

    Returns:
        bool: 转账成功返回True

    Raises:
        InvalidAmountError: 转账金额为负数或零
        InsufficientBalanceError: 余额不足
        ValueError: 账户不能是同一个
    """
    # 检查转账金额
    if amount <= 0:
        raise InvalidAmountError(f"转账金额必须为正数，当前金额: {amount}")

    # 检查余额是否足够
    if accountA['balance'] < amount:
        raise InsufficientBalanceError(
            f"账户 {accountA['account_id']} 余额不足。当前余额: {accountA['balance']}, 需要: {amount}"
        )

    # 检查是否是同一个账户
    if accountA['account_id'] == accountB['account_id']:
        raise ValueError("不能向同一账户转账")

    # 执行转账操作
    accountA['balance'] -= amount
    accountB['balance'] += amount

    return True