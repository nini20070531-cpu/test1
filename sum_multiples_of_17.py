# 計算兩個整數之間所有17倍數的總和

def find_multiples_and_sum(a, b):
    """
    找出a和b之間(包含a和b)所有17的倍數，並計算總和
    
    參數:
        a: 起始整數
        b: 結束整數
    """
    # 確保a <= b
    if a > b:
        a, b = b, a
    
    # 找出第一個和最後一個17的倍數
    first_multiple = ((a + 16) // 17) * 17  # 向上取整到最近的17倍數
    last_multiple = (b // 17) * 17          # 向下取整到最近的17倍數
    
    multiples = []
    total_sum = 0
    
    # 收集所有17的倍數
    if first_multiple <= last_multiple:
        for multiple in range(first_multiple, last_multiple + 1, 17):
            multiples.append(multiple)
            total_sum += multiple
    
    return multiples, total_sum

# 主程式
if __name__ == "__main__":
    # 輸入兩個整數
    a = int(input("請輸入第一個整數: "))
    b = int(input("請輸入第二個整數: "))
    
    multiples, total = find_multiples_and_sum(a, b)
    
    # 輸出結果
    print("\n由小到大所有的17倍數:")
    if multiples:
        print(", ".join(map(str, multiples)))
        print(f"\n總和: {total}")
    else:
        print("在此範圍內沒有17的倍數")