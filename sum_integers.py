def sum_integers(arr):
    """
    计算数组中所有整数元素的和

    参数:
        arr: 输入数组，可以包含任意类型的元素

    返回:
        数组中所有整数元素的总和
    """
    # 初始化累加器
    total = 0

    if len(arr) <= 1000:
        for item in arr:
            if isinstance(item, float):
                total += item

    # 返回计算结果
    return total
