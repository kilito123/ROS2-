import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class CommandPub(Node):
        #指令发布节点
    def __init__(self):
        #初始化节点
        super().__init__("command_pub")

        # 启动日志
        self.get_logger().info("发布者启动成功")

        # 创建发布者,队列深度10
        self.publisher_ = self.create_publisher(String, "/command", 10)

        # 五条指令，按顺序循环发送
        self.commands = ["backup", "stop", "backup", "bad", "report"]

        # 当前发送到哪一条了
        self.index = 0

        # 定时器，周期1秒
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):

        # 构造 String 消息
        msg = String()
        msg.data = self.commands[self.index]

        # 发布出去
        self.publisher_.publish(msg)

        # 打印日志，方便调试时看到发了什么
        self.get_logger().info(f"发布: {msg.data}")

        # 索引循环，到末尾就回到0
        self.index = (self.index + 1) % len(self.commands)


def main(args=None):
    # 初始化 rclpy
    rclpy.init(args=args)

    # 创建节点实例
    node = CommandPub()

    # spin 进入事件循环，节点开始工作
    rclpy.spin(node)

    # 清理资源
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()