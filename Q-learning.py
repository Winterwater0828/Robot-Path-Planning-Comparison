import numpy as np
import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 1.地图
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

frames = []

# Q-Learning参数
ACTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # 上 下 左 右
ACTION_NAMES = ['up', 'down', 'left', 'right']

alpha = 0.1      #学习率
gamma = 0.9      #折扣因子
epsilon = 0.2    #探索概率
episodes = 500   #训练轮数

# Q表：{(y,x): [up, down, left, right]}
Q = {}

def get_q(state):
    if state not in Q:
        Q[state] = [0.0, 0.0, 0.0, 0.0]
    return Q[state]

# 单步执行
def step(state, action_idx):
    dy, dx = ACTIONS[action_idx]
    ny, nx = state[0] + dy, state[1] + dx

    # 越界或撞墙
    if not (0 <= ny < rows and 0 <= nx < cols):
        return state, -10, False
    if grid[ny][nx] == 1:
        return state, -10, False

    next_state = (ny, nx)
    # 到达终点
    if next_state == end:
        return next_state, 100, True
    # 普通一步
    return next_state, -1, False

# Q-Learning 训练
best_path = []
best_visited = np.zeros((rows, cols), dtype=bool)

for ep in range(episodes):
    state = start
    done = False

    while not done:
        # ε-greedy
        if random.random() < epsilon:
            action = random.randint(0, 3)
        else:
            q_vals = get_q(state)
            action = np.argmax(q_vals)

        next_state, reward, done = step(state, action)
        # Q更新
        old_q = get_q(state)[action]
        next_max = max(get_q(next_state)) if not done else 0
        new_q = old_q + alpha * (reward + gamma * next_max - old_q)
        get_q(state)[action] = new_q
        frame = np.copy(grid)
        frames.append(frame)
        state = next_state

# 训练好的Q表走最优路径
state = start
path = [state]
visited = np.zeros((rows, cols), dtype=bool)
visited[start] = True

while state != end:
    q_vals = get_q(state)
    action = np.argmax(q_vals)
    dy, dx = ACTIONS[action]
    ny, nx = state[0] + dy, state[1] + dx

    if not (0 <= ny < rows and 0 <= nx < cols):
        break
    if grid[ny][nx] == 1:
        break

    state = (ny, nx)
    path.append(state)
    visited[state] = True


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

    ax.set_title(f"Q-learning: {len(path)}")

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

    ax.set_title(f"Q-learning: {frame + 1}")

# 普通可视化
#ani = animation.FuncAnimation(fig, visualization, frames, interval=50, repeat=False)

# 动态可视化
ani = animation.FuncAnimation(fig, Dynamic_visualization, frames, interval=50, repeat=False)
plt.show()