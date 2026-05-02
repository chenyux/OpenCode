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

    for item in arr:
        if isinstance(item, int):
            total += item

    # 返回计算结果
    return total

def main():
    # 测试用例
    test_array = [1, 2.5, 'hello', 3, 4.0, None, 5]
    result = sum_integers(test_array)
    print(f"数组中所有整数元素的和为: {result}")
    # 预期输出: 数组中所有整数元素的和为: 9 

if __name__ == "__main__":    
    main()
