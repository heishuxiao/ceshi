import pytest
import coverage
from bank import transfer, InsufficientBalanceError, InvalidAmountError


def test_transfer_normal():
    """测试正常跨用户转账"""
    accountA = {'account_id': 'A001', 'balance': 1000}
    accountB = {'account_id': 'B001', 'balance': 500}

    # 执行转账
    result = transfer(accountA, accountB, 300)

    # 验证结果
    assert result == True
    assert accountA['balance'] == 700  # 1000 - 300
    assert accountB['balance'] == 800  # 500 + 300


def test_transfer_negative():
    """测试负数金额转账"""
    accountA = {'account_id': 'A001', 'balance': 1000}
    accountB = {'account_id': 'B001', 'balance': 500}

    with pytest.raises(InvalidAmountError):
        transfer(accountA, accountB, -100)


def test_transfer_insufficient_balance():
    """测试余额不足的情况"""
    accountA = {'account_id': 'A001', 'balance': 1000}
    accountB = {'account_id': 'B001', 'balance': 500}

    with pytest.raises(InsufficientBalanceError):
        transfer(accountA, accountB, 1500)


def test_transfer_zero_amount():
    """测试零金额转账"""
    accountA = {'account_id': 'A001', 'balance': 1000}
    accountB = {'account_id': 'B001', 'balance': 500}

    with pytest.raises(InvalidAmountError):
        transfer(accountA, accountB, 0)


def test_transfer_same_account():
    """测试向同一账户转账"""
    accountA = {'account_id': 'A001', 'balance': 1000}

    with pytest.raises(ValueError):
        transfer(accountA, accountA, 100)


def test_transfer_boundary_amount():
    """测试边界金额（刚好等于余额）"""
    accountA = {'account_id': 'A001', 'balance': 1000}
    accountB = {'account_id': 'B001', 'balance': 500}

    result = transfer(accountA, accountB, 1000)  # 刚好等于余额

    assert result == True
    assert accountA['balance'] == 0
    assert accountB['balance'] == 1500


