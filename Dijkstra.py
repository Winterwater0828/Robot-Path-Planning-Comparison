import numpy as np
import heapq
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 地图
grid = np.array([
    [0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0, 1, 1, 1, 0],
    [0, 1, 0, 1, 0, 1, 0, 1, 0],  # 起点 S(2,2)
    [0, 1, 0, 1, 0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0],  # 终点 E(6,6)
    [0, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 0]
])

start, end = (2,2), (6,6)
rows, cols = grid.shape

# Dijkstra 算法
def dijkstra(grid, start, end):
    INF = float('inf')
    # dist[y][x]：起点到该点的最短距离
    dist = np.full((rows, cols), INF)
    dist[start] = 0
    # visited[y][x]：是否已确定最短路径
    visited = np.zeros((rows, cols), dtype=bool)
    # parent 用于回溯路径
    parent = {}
    # 优先队列：(距离, (y, x))
    pq = []
    heapq.heappush(pq, (0, start))
    frames = [] # 记录搜索过程的帧，用于动态可视化路径显示
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while pq:
        current_dist, current = heapq.heappop(pq)
        frames.append((current))  
        # 如果已经处理过，跳过
        if visited[current]:
            continue
        visited[current] = True

        # 到达终点
        if current == end:
            break
        for dy, dx in directions:
            ny, nx = current[0] + dy, current[1] + dx

            if not (0 <= ny < rows and 0 <= nx < cols):
                continue
            if grid[ny][nx] == 1:  # 障碍
                continue

            new_dist = current_dist + 1  # 每步代价为 1

            if new_dist < dist[ny][nx]:
                dist[ny][nx] = new_dist
                parent[(ny, nx)] = current
                heapq.heappush(pq, (new_dist, (ny, nx)))

    # 回溯路径
    path = []
    if end in parent or end == start:
        cur = end
        while cur != start:
            path.append(cur)
            cur = parent[cur]
        path.append(start)
        path.reverse()

    return path, visited, frames

# 运行 Dijkstra
path, visited, frames = dijkstra(grid, start, end)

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

    ax.set_title(f"Dijkstra: {len(path)}")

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

    ax.set_title(f"Dijkstra: {frame + 1} / {total_frames}")

# 普通可视化
#ani = animation.FuncAnimation(fig, visualization, total_frames, interval=50, repeat=False)

# 动态可视化
ani = animation.FuncAnimation(fig, Dynamic_visualization, total_frames, interval=50, repeat=False)
plt.show()