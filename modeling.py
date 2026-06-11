import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

# 1. 读取您上传的原图
# 请确保图片路径正确
img_path = "image_cafa3f.png" 
img = Image.open(img_path)

# 2. 创建一个 matplotlib 图像，并铺满原图
fig, ax = plt.subplots(figsize=(12, 8), dpi=150)
ax.imshow(img)
ax.axis('off') # 隐藏坐标轴

# 3. 添加建模信息文本框 (CRP Modeling)
# 目标函数公式
objective_text = r"$\min \sum_{k=0}^{m-1} Cost(a_k)$"
ax.text(0.35, 0.25, objective_text, transform=ax.transAxes, 
        fontsize=24, color='black', weight='bold',
        bbox=dict(facecolor='white', alpha=0.85, edgecolor='gray', boxstyle='round,pad=0.5'))

# 物理环境参数
params_text = (
    "B = 5\n"
    "H = 5\n"
    "Fullness = 70%\n"
    "Optimal: $w_1=1, w_2=1, w_3=0$"
)
ax.text(0.65, 0.25, params_text, transform=ax.transAxes, 
        fontsize=16, color='black',
        bbox=dict(facecolor='white', alpha=0.85, edgecolor='gray', boxstyle='round,pad=0.5'))

# 标题
ax.text(0.05, 0.90, "CRP Modeling & Optimization", transform=ax.transAxes, 
        fontsize=28, color='black', weight='bold',
        bbox=dict(facecolor='white', alpha=0.9, edgecolor='none'))

# 4. 在右下角插入一个子图 (算法对比折线图)
# 设定子图位置 [left, bottom, width, height] (相对于Figure的比例)
ax_sub = fig.add_axes([0.65, 0.15, 0.25, 0.25])

# 模拟消融实验的数据走势
x = np.linspace(0, 150, 100)
y_greedy = 50 * (1 - np.exp(-x/50)) + x/10  # 贪心算法发散
y_classic = 30 * (1 - np.exp(-x/30))        # 经典A*
y_heuristic = 20 * (1 - np.exp(-x/80))      # 多维特征A*

ax_sub.plot(x, y_greedy, label="Greedy (failing)", color="#FF6347", linewidth=2)
ax_sub.plot(x, y_classic, label="Classic A* (slow)", color="#4682B4", linewidth=2)
ax_sub.plot(x, y_heuristic, label="Heuristic A* (fast)", color="#32CD32", linewidth=2)

ax_sub.set_title("Algorithm Performance", fontsize=10)
ax_sub.legend(fontsize=8, loc='lower right')
ax_sub.grid(True, linestyle='--', alpha=0.5)

# 5. 保存带有建模信息的新图片
output_path = "CRP_Modeling_Overlay.png"
plt.savefig(output_path, bbox_inches='tight', pad_inches=0)
plt.close()

print(f"新图片已成功生成并保存为: {output_path}")