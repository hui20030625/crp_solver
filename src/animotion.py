import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.patches as patches

# ================= 1. 环境与参数配置 =================
STACKS = 4             # 堆场列数
TIERS = 4              # 最大层高
CONTAINER_WIDTH = 0.8  # 集装箱宽度
CONTAINER_HEIGHT = 0.8 # 集装箱高度

# 初始化画布
fig, ax = plt.subplots(figsize=(8, 6))
ax.set_xlim(-1, STACKS)
ax.set_ylim(-0.5, TIERS + 1.5) # 留出顶部起重机移动的空间
ax.set_aspect('equal')
ax.axis('off') # 隐藏坐标轴，让画面更干净

# 绘制地面
ax.plot([-1, STACKS], [0, 0], color='#475569', linewidth=3)
ax.text(STACKS/2 - 0.5, -0.4, "Terminal Ground", ha='center', color='#64748b', fontsize=12)

# 初始集装箱状态 (字典格式：{编号: [列号_X, 层号_Y]})
containers = {
    1: [0, 0], # 在第0列，最底层
    2: [0, 1], # 压在1上面
    3: [1, 0],
    4: [2, 0]
}

# 绘制初始集装箱
patches_dict = {}
colors = ['#ef4444', '#3b82f6', '#10b981', '#f59e0b'] # 红, 蓝, 绿, 黄

for cid, pos in containers.items():
    # 画方块
    rect = patches.Rectangle(
        (pos[0] - CONTAINER_WIDTH/2, pos[1]), 
        CONTAINER_WIDTH, CONTAINER_HEIGHT, 
        facecolor=colors[cid-1], edgecolor='black', linewidth=1.5
    )
    ax.add_patch(rect)
    # 加上文字编号
    text = ax.text(pos[0], pos[1] + CONTAINER_HEIGHT/2, f'C{cid}', 
                   ha='center', va='center', color='white', fontweight='bold', fontsize=12)
    patches_dict[cid] = {'rect': rect, 'text': text}

# ================= 2. 定义移位动作 =================
# 格式: (集装箱编号, 目标列, 目标层)
moves = [
    (2, 3, 0), # 动作1：把蓝色的C2移到最右边(第3列)的地面
    (1, 1, 1), # 动作2：把红色的C1移到第1列，叠在C3上面
]

# ================= 3. 动画逻辑 =================
fps = 30
duration_per_move = 1.5 # 每个动作耗时 1.5 秒
frames_per_move = int(fps * duration_per_move)
total_frames = len(moves) * frames_per_move

def update(frame):
    # 计算当前在执行哪个动作
    move_idx = frame // frames_per_move
    if move_idx >= len(moves):
        return [p for c in patches_dict.values() for p in c.values()]
    
    step = frame % frames_per_move
    progress = step / frames_per_move # 进度 0.0 到 1.0
    
    cid, target_s, target_t = moves[move_idx]
    start_s, start_t = containers[cid]
    
    # 将移动拆分为3个阶段：起吊(上升) -> 平移 -> 放下(下降)
    safe_height = TIERS + 0.2
    curr_x, curr_y = start_s, start_t
    
    if progress < 0.3:
        # 阶段1：垂直上升 (占30%时间)
        p = progress / 0.3
        curr_y = start_t + (safe_height - start_t) * p
    elif progress < 0.7:
        # 阶段2：水平移动 (占40%时间)
        p = (progress - 0.3) / 0.4
        curr_x = start_s + (target_s - start_s) * p
        curr_y = safe_height
    else:
        # 阶段3：垂直下降 (占30%时间)
        p = (progress - 0.7) / 0.3
        curr_x = target_s
        curr_y = safe_height + (target_t - safe_height) * p
        
    # 更新画面中对应集装箱的位置
    rect = patches_dict[cid]['rect']
    text = patches_dict[cid]['text']
    rect.set_xy((curr_x - CONTAINER_WIDTH/2, curr_y))
    text.set_position((curr_x, curr_y + CONTAINER_HEIGHT/2))
    
    # 动作结束时，更新后台状态数据
    if step == frames_per_move - 1:
        containers[cid] = [target_s, target_t]
        
    return [p for c in patches_dict.values() for p in c.values()]

# 创建动画对象
ani = animation.FuncAnimation(fig, update, frames=total_frames, interval=1000/fps, blit=True)

# ================= 4. 导出为视频/动图 =================
print("🎥 正在渲染动画，请稍候...")
try:
    # 优先尝试保存为高质量 MP4 (需要系统中安装了 ffmpeg)
    ani.save('demo.mp4', writer='ffmpeg', fps=fps, dpi=150)
    print("✅ 成功生成 demo.mp4！可以将其拖入 PPT 中了。")
except Exception as e:
    print("⚠️ 无法生成 MP4 (可能未安装 FFmpeg)。正在自动降级为您生成 GIF...")
    # 如果失败，利用 pillow 保存为 GIF 格式，PPT同样完全支持
    ani.save('demo.gif', writer='pillow', fps=fps, dpi=120)
    print("✅ 成功生成 demo.gif！请在文件夹中找到它并拖入 PPT。")