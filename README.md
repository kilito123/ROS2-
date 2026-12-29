[README.md](https://github.com/user-attachments/files/36967794/README.md)
# rm_exam

ROBOVIGOR 算法组入队考核 —— ROS2 实操项目

---

## 项目说明

本项目包含三个 ROS2 节点，分别实现话题发布/订阅和服务调用：

- **command_pub**：定时发布指令消息
- **command_stat**：订阅指令并统计，收到 report 时请求服务
- **sum_server**：提供加法服务，返回两个数的和

---

## 运行顺序

必须先启动服务端，再启动发布者，最后启动订阅者：

1. sum_server（服务端）
2. command_pub（发布者）
3. command_stat（订阅者/客户端）

---

## 编译与运行命令

```bash
# 进入工作空间根目录
cd ~/exam/task_1/chapt3/chapt3_ws

# 编译
colcon build

# 加载环境
source install/setup.bash
```

### 终端 1 —— 启动服务端

```bash
ros2 run rm_exam sum_server
```

### 终端 2 —— 启动发布者

```bash
ros2 run rm_exam command_pub
```

### 终端 3 —— 启动订阅者

```bash
ros2 run rm_exam command_stat
```

> 每个终端都需要先执行 `source install/setup.bash`

---

## 运行示例

完整接收两轮后的预期输出：

| 轮次  | 触发条件       | backup 计数 | stop 计数 | sum |
|:---:|:----------:|:---------:|:-------:|:---:|
| 第1轮 | 第1个 report | 2         | 1       | 3   |
| 第2轮 | 第2个 report | 4         | 2       | 6   |

### 各节点输出示例

**sum_server：**

```
[INFO] [sum_server]: sum_server 已启动，等待请求...
[INFO] [sum_server]: 收到请求: a=2 b=1  返回 sum=3
[INFO] [sum_server]: 收到请求: a=4 b=2  返回 sum=6
```

**command_pub：**

```
[INFO] [command_pub]: 发布者启动成功
[INFO] [command_pub]: 发布: backup
[INFO] [command_pub]: 发布: stop
[INFO] [command_pub]: 发布: backup
[INFO] [command_pub]: 发布: bad
[INFO] [command_pub]: 发布: report
...
```

**command_stat：**

```
[INFO] [command_stat]: 收到指令: backup  速度: -0.2  backup: 1  stop: 0
[INFO] [command_stat]: 收到指令: stop  速度: 0.0  backup: 1  stop: 1
[INFO] [command_stat]: 收到指令: backup  速度: -0.2  backup: 2  stop: 1
[WARN] [command_stat]: 收到未知指令: bad
[INFO] [command_stat]: report 响应: a=2 b=1 sum=3
...
```

### 服务离线场景

若第一轮 sum_server 未启动，command_stat 收到 report 时输出：

```
[INFO] [command_stat]: 等待服务上线
```

等服务恢复后，下一条 report 再正常请求，不会补发。

---

## 项目结构

```
rm_exam/
├── rm_exam/
│   ├── __init__.py
│   ├── command_pub.py      # 发布者
│   ├── command_stat.py     # 订阅者 + 客户端
│   └── sum_server.py       # 服务节点
├── resource/
│   └── rm_exam
├── package.xml
├── setup.py
└── README.md
```

---

## 依赖

- ROS 2 Humble
- `rclpy`
- `std_msgs`
- `example_interfaces`

---

## AI 使用情况

AI差错，搜索，构建文件环境，核心代码逻辑的查漏补缺，以及README完成。


