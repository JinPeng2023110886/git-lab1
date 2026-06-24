# main.py
import os
import sys

# 强行将当前 main.py 所在的文件夹路径加入系统路径
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# 确保路径注入后，再进行自定义模块的导入
from data_loader import load_dataset
from naive_join import naive_similarity_join

def main():
    # 1. 设置数据集路径（确保 AOL.txt 放在 lab_1 文件夹下）
    file_path = "dataset/E1_AOL-out.txt" 
    
    if not os.path.exists(file_path):
        # 帮你在报错时打印出绝对路径，方便排查文件放对地方没有
        abs_path = os.path.abspath(file_path)
        print(f"错误：未找到文件，请确保 AOL.txt 放在该位置: {abs_path}")
        return
        
    # 2. 加载数据
    R_full = load_dataset(file_path)
    
    # 【新增临时抽样】因为 6.5 万数据双重循环太慢了，我们先抽样前 5000 个集合做验证
    SAMPLE_SIZE = 5000
    R = R_full[:SAMPLE_SIZE]
    print(f"[提示] 为了防止跑太久，当前实验已启用抽样，仅计算前 {SAMPLE_SIZE} 个集合。")
    
    # 3. 设置实验阈值 c (交集大小至少为 c)
    c = 3 
    print(f"\n--- 开始实验，当前设置交集阈值 c = {c} ---")
    
    # 4. 运行 Naïve 算法
    naive_results, naive_time = naive_similarity_join(R, c)
    
    print("\n--- 第一阶段测试成功！ ---")
    print(f"数据集中前5个集合在内存中的样子(展示给老师看):")
    count = 0
    for idx, r in enumerate(R):
        if r:
            print(f"  R[{idx}] -> 长度: {r[0]}, 元素: {r[1:6]}...")
            count += 1
            if count >= 5: break

if __name__ == "__main__":
    main()

#修改