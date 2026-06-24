# naive_join.py
import time

def intersect_size_two_pointer(r, s):
    """
    核心算法：使用双指针计算两个有序集合的交集大小
    r, s 结构均为: [length, e1, e2, ...]
    """
    if not r or not s:
        return 0
        
    len_r = r[0]
    len_s = s[0]
    
    # 指针分别指向两个集合的第一个真实元素（索引为 1）
    p_r = 1
    p_s = 1
    intersect_count = 0
    
    # 双指针联动扫描
    while p_r <= len_r and p_s <= len_s:
        if r[p_r] == s[p_s]:
            intersect_count += 1
            p_r += 1
            p_s += 1
        elif r[p_r] < s[p_s]:
            p_r += 1  # 较小的指针往后移
        else:
            p_s += 1  # 较小的指针往后移
            
    return intersect_count

def naive_similarity_join(R, c):
    """
    Naïve 算法：双重循环求解集合相似性连接
    输入: 集族 R, 交集大小阈值 c
    输出: 满足条件的集合对集合 (用于和 MinHash 结果做对比)
    """
    results = set()
    num_sets = len(R)
    
    start_time = time.time()
    
    # 两重循环，遍历所有不重复的集合对 <i, j>
    for i in range(num_sets):
        if not R[i]: continue  # 跳过空集合
        for j in range(i + 1, num_sets):
            if not R[j]: continue
            
            # 剪枝优化：如果某个集合的总长度比阈值 c 还小，交集绝不可能 >= c
            if R[i][0] < c or R[j][0] < c:
                continue
                
            # 调用双指针计算交集
            curr_intersect = intersect_size_two_pointer(R[i], R[j])
            if curr_intersect >= c:
                # 存入结果，统一格式为 (小ID, 大ID)
                results.add((i, j))
                
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"[Naive] 计算完毕。耗时: {elapsed_time:.4f} 秒，找到 {len(results)} 个满足条件的相似对。")
    return results, elapsed_time