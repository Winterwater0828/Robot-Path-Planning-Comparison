import numpy as np
import matplotlib.pyplot as plt
from collections import deque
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

# BFS搜索
def bfs(grid, start, end):
    rows, cols = grid.shape

    # 四个方向：上、下、左、右
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    found = False
    queue = deque()
    queue.append(start)

    # 用于储存已经遍历过的点的集合
    visited = np.zeros((rows, cols), dtype=bool)
    visited[start] = True

    # 回溯最短路径
    parent = {start: None} 
    
    # 记录搜索过程的帧，用于动态可视化路径显示
    frames = []  
    
    while queue:
        current = queue.popleft()
        frames.append(current)
        # 到达终点
        if current == end:
            found = True
            break

        for dx, dy in directions:
            nx, ny = current[0] + dx, current[1] + dy # 遍历所有的相邻点
            if 0 <= nx < rows and 0 <= ny < cols:
                if grid[nx][ny] == 0 and not visited[nx, ny]:
                    visited[nx, ny] = True
                    parent[(nx, ny)] = current
                    queue.append((nx, ny))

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

path, frames = bfs(grid, start, end)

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

    ax.set_title(f"BFS: {len(path)}")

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

    ax.set_title(f"BFS: {frame + 1} / {total_frames}")

# 普通可视化
#ani = animation.FuncAnimation(fig, visualization, total_frames, interval=50, repeat=False)

# 动态可视化
ani = animation.FuncAnimation(fig, Dynamic_visualization, total_frames, interval=50, repeat=False)
plt.show()