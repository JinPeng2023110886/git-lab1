# data_loader.py
import collections

def load_dataset(file_path):
    """
    加载物理数据集，将其转化为内存中的有序集合族
    物理格式: i j 或 i\tj (支持空格或制表符分隔)
    内存格式: R[i][0] = 元素个数, R[i][1:] = 具体元素(升序)
    """
    raw_sets = collections.defaultdict(list)
    
    print(f"[DataLoader] 开始读取文件: {file_path} ...")
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                continue
            try:
                # 【已修正】不传参数的 split() 会自动处理空格和 \t
                parts = line.strip().split()
                if len(parts) < 2:
                    continue
                set_id = int(parts[0])
                element = int(parts[1])
                raw_sets[set_id].append(element)
            except ValueError:
                # 容错：跳过可能存在的异常行
                continue

    # 找出最大集合 ID，保证 R 数组索引连续
    max_id = max(raw_sets.keys()) if raw_sets else 0
    R = [[] for _ in range(max_id + 1)]
    
    for set_id, elements in raw_sets.items():
        # 元素去重并排序（确保有序数组）
        unique_sorted_elems = sorted(list(set(elements)))
        # 首位存长度，后面接有序元素
        R[set_id] = [len(unique_sorted_elems)] + unique_sorted_elems
        
    print(f"[DataLoader] 加载完成。共解析出 {len(raw_sets)} 个有效集合。")
    return R