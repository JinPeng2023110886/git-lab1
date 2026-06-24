import numpy as np
import matplotlib.pyplot as plt

## 此文件主要用于根据相似度阈值 c 选择合适的 LSH 算法参数 (b 和 r)
## 核心数学原理：
## 1. 两个集合的 Jaccard 相似度为 s (即代码中的 i)
## 2. 在某一个 Band 中，r 行签名全部相同的概率是：s^r
## 3. 在该 Band 中，r 行签名不全相同的概率是：1 - s^r
## 4. 在全部 b 个 Band 中，没有任何一个 Band 完全相同的概率是：(1 - s^r)^b
## 5. 至少有一个 Band 完全相同（即被 LSH 算法分入同一个桶、成为候选对）的概率是：P = 1 - (1 - s^r)^b

# 超参数设置
b = 20  # Band 的数量
r = 2   # 每个 Band 中的行数

# 在 0 到 1 之间均匀生成 100 个点，代表两个集合可能存在的 Jaccard 相似度 (s)
x = np.linspace(0, 1, 100).tolist()

# 根据上面的 LSH 概率公式，计算出每个相似度对应的“分桶成功概率”
# 这会生成一条典型的“S 型曲线” (S-curve)
y = [1 - pow((1 - pow(i, r)), b) for i in x]

# 绘制 S 曲线
plt.plot(x, y, label=f'b={b}, r={r}')

# 加上图表基础标签，方便观察
plt.title('LSH S-Curve (Probability of becoming a candidate)')
plt.xlabel('Jaccard Similarity (s)')
plt.ylabel('Probability of Sharing a Bucket (P)')
plt.grid(True) # 开启网格线，更方便看出拐点 (Threshold 约等于 (1/b)^(1/r))
plt.legend()

# 渲染展示图表
plt.show()
# This is a change for R5
