def divide(a, b):
    """
    除法函数
    缺陷：未检查除数为0的情况
    """
    return a / b

def find_max(lst):
    """
    查找列表最大值
    缺陷：如果列表全是负数，返回结果错误（初始值为0）
    """
    max_val = 0  # 缺陷：应该初始化为lst[0]或负无穷
    for x in lst:
        if x > max_val:
            max_val = x
    return max_val

def get_item(lst, idx):
    """
    获取列表指定索引的元素
    缺陷：未检查索引越界
    """
    return lst[idx]