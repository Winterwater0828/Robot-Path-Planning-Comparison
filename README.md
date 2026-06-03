# 机器人避障寻径问题实验：BFS vs A* vs Dijkstra vs Q-learning

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> 同济大学《机器人避障寻径》课程实验项目

## 📖 项目简介

本项目在静态栅格地图上系统实现并对比了**四种路径规划算法**：

| 算法 | 类型 | 特点 |
|------|------|------|
| BFS | 盲目搜索 | 无权图最短路径，逐层扩展 |
| A* | 启发式搜索 | 曼哈顿距离启发，综合性能最优 |
| Dijkstra | 贪心搜索 | 全面搜索，作为最短路径基准 |
| Q-learning | 强化学习 | 无模型，奖励驱动，适应环境 |

## 🗺️ 实验场景

### 场景1（基础场景）
- 地图大小：9×9
- 起点 S：(2,2)
- 终点 E：(6,6)
- 障碍物：蓝色方块

### 场景2（高难度场景）
- 更复杂的障碍物布局
- 测试算法的泛化能力

## 📁 项目结构

```
robot-path-planning/
├── A.py                    # A* 算法实现
├── BFS.py                  # BFS 算法实现
├── Dijkstra.py             # Dijkstra 算法实现
├── Q-learning.py           # Q-learning 强化学习实现
├── test.py                 # 测试脚本
├── 机器人避障寻径问题实验-Q-learning.pdf  # 实验报告
├── Astar动态效果.GIF       # A* 动态可视化示例
├── BFS动态效果.GIF         # BFS 动态可视化示例
├── Dijkstra动态效果.GIF    # Dijkstra 动态可视化示例
└── README.md
```

## 🚀 快速开始

### 环境要求

```bash
pip install numpy matplotlib heapq collections random
```

### 运行示例

```bash
# 运行 A* 算法
python A.py

# 运行 BFS 算法
python BFS.py

# 运行 Dijkstra 算法
python Dijkstra.py

# 运行 Q-learning 算法
python Q-learning.py
```

## 🎬 动态可视化效果

项目支持两种可视化模式：

1. **普通可视化**：仅显示最终最短路径
2. **动态可视化**：
   - 灰色方块：算法探索过的节点
   - 红色方块：最终找到的最短路径
   - 黄色方块：起点
   - 绿色方块：终点
   - 蓝色方块：障碍物

### 效果示例

| 算法 | 动态效果 |
|------|----------|
| BFS | 逐层向外扩展，均匀探索 |
| A* | 指向性明显，优先向终点方向探索 |
| Dijkstra | 全面扩散，最终收敛 |
| Q-learning | 随机探索，逐步优化 |

## 📊 算法对比

| 指标 | BFS | A* | Dijkstra | Q-learning |
|------|-----|-----|----------|------------|
| 最短路径保证 | ✅ | ✅ | ✅ | ❌ |
| 依赖全局地图 | ✅ | ✅ | ✅ | ❌ |
| 启发函数 | ❌ | ✅ (曼哈顿距离) | ❌ | ❌ |
| 训练需求 | ❌ | ❌ | ❌ | ✅ |
| 时间复杂度 | O(V+E) | 最坏 O(V+E) | O(VlogV) | O(K·V) |
| 空间复杂度 | O(V) | O(V) | O(V) | O(V) |
| 适用场景 | 小规模无权图 | 大规模静态图 | 带权图基准 | 动态/未知环境 |

## 🔬 核心算法实现

### A* 启发函数

```python
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])  # 曼哈顿距离
```

### Q-learning 更新公式

```python
new_q = old_q + alpha * (reward + gamma * next_max - old_q)
```

## 📈 实验结果

| 算法 | 最短路径长度 | 探索节点数 | 是否找到最优 |
|------|-------------|-----------|-------------|
| BFS | 12 | 较多 | ✅ |
| A* | 12 | 较少 | ✅ |
| Dijkstra | 12 | 最多 | ✅ |
| Q-learning (500轮) | 12 | - | ✅ (训练后) |

## 💡 实验总结

1. **A* 算法**综合性能最优，适合大规模静态地图
2. **BFS** 简单可靠，适合无权图
3. **Dijkstra** 提供基准，但效率较低
4. **Q-learning** 不依赖全局地图，适合动态环境，但训练成本高

## 🔧 可改进方向

- [ ] 引入动态障碍物场景
- [ ] 实现 DQN (深度 Q 网络) 处理连续状态空间
- [ ] 对比 RRT、PRM 等采样-based 算法
- [ ] 添加机器人转向成本与运动学约束
