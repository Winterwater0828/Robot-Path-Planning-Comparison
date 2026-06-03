import numpy as np
import heapq
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 地图定义
grid = np.array([
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 0, 0, 0],
    [0, 1, 0, 0, 1, 0, 0, 0],
    [0, 1, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
])

start, end = (2, 3), (4, 7)
rows, cols = grid.shape

# A* 搜索
def astar(grid, start, end):
    rows, cols = grid.shape
    found = False
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] # 上下左右四个方位
    open_set = [] # 优先队列
    heapq.heappush(open_set, (0, start)) # (f(n), 位置)
    g_score = np.full((rows, cols), np.inf)
    g_score[start] = 0
    parent = {start: None} # 回溯路径
    frames = [] # 记录搜索过程的帧，用于动态可视化路径显示

    # 启发函数：曼哈顿距离
    def heuristic(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    while open_set:
        _, current = heapq.heappop(open_set)
        frames.append((current))  

        # 找到终点
        if current == end:
            found = True
            break  

        for dx, dy in directions:
            ny, nx = current[0] + dy, current[1] + dx
            if 0 <= ny < rows and 0 <= nx < cols:
                if grid[ny][nx] != 1:  # 不是障碍
                    new_g = g_score[current] + 1  # 计算g(n)
                    if new_g < g_score[ny][nx]:
                        parent[(ny, nx)] = current
                        g_score[ny][nx] = new_g # 更新g(n)
                        f_score = new_g + heuristic((ny, nx), end)  # 计算f(n)
                        heapq.heappush(open_set, (f_score, (ny, nx)))

    # 回溯最短路径
    path = []
    if found:
        cur = end
        while cur != start:
            path.append(cur)
            cur = parent[cur]
        path.append(start)
        path.reverse()
    else:
        print("未找到路径")

    return path, frames

path, frames = astar(grid, start, end)

print("最短路径:", path)

# 总帧数=搜索帧+最短路径帧
total_frames = len(frames) + len(path)

# 创建画布和坐标轴
fig, ax = plt.subplots(figsize=(6, 6))

# 设置网格线
ax.set_xticks(np.arange(0, cols, 1))
ax.set_yticks(np.arange(0, rows, 1))
ax.grid(True, color='black', linewidth=0.5)

# 设置坐标轴范围 & 翻转Y轴
ax.set_xlim([0, cols])
ax.set_ylim([rows , 0]) 

# 画墙壁
for x in range(rows):
    for y in range(cols):
        if grid[x][y] == 1:
            ax.add_patch(plt.Rectangle((y, x), 1, 1, color='blue', alpha=0.8)) 

def visualization(frame):
    # 画最短路径
    for i in range(len(path)):  
        x, y = path[i]
        ax.add_patch(plt.Rectangle((y, x), 1, 1, color='red', alpha=1))
     
    # 画起点和终点
    ax.add_patch(plt.Rectangle((start[1], start[0]), 1, 1, color='yellow',  alpha=1))
    ax.add_patch(plt.Rectangle((end[1], end[0]), 1, 1, color='green',  alpha=1))

    ax.set_title(f"A*: {len(path)}")

def Dynamic_visualization(frame):
    # 画搜索过程
    if frame < len(frames):
        for i in range(frame + 1):
            x, y = frames[i]
            ax.add_patch(plt.Rectangle((y, x), 1, 1, color='gray', alpha=0.4))
    # 画最短路径
    else:  
        index = frame - len(frames)
        for i in range(index + 1):
            x, y = path[i]
            ax.add_patch(plt.Rectangle((y, x), 1, 1, color='red', alpha=0.6))
      
    # 画起点和终点
    ax.add_patch(plt.Rectangle((start[1], start[0]), 1, 1, color='yellow',  alpha=1))
    ax.add_patch(plt.Rectangle((end[1], end[0]), 1, 1, color='green',  alpha=1))

    ax.set_title(f"A*: {frame + 1} / {total_frames}")

# 普通可视化
#ani = animation.FuncAnimation(fig, visualization, total_frames, interval=50, repeat=False)

# 动态可视化
ani = animation.FuncAnimation(fig, Dynamic_visualization, total_frames, interval=50, repeat=False)
plt.show()