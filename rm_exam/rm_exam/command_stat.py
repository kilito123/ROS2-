import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from example_interfaces.srv import AddTwoInts


class CommandStat(Node):
        #指令统计节点 —— 兼做服务客户端

    def __init__(self):
        super().__init__("command_stat")
       # 订阅 /command 话题
        self.subscription_ = self.create_subscription(
            String, "/command", self.command_callback, 10
        )

        # 创建 AddTwoInts 服务客户端
        self.client_ = self.create_client(AddTwoInts, "/add_two_ints_srv")

        # backup初始化
        self.backup_count = 0

        # stop初始化
        self.stop_count = 0


    def command_callback(self, msg):

        cmd = msg.data

        if cmd == "backup":
            self.backup_count += 1
            speed = -0.2

            self.get_logger().info(
                f"收到指令: {cmd}  速度: {speed}  "
                f"backup: {self.backup_count}  stop: {self.stop_count}"
            )

        elif cmd == "stop":
            self.stop_count += 1
            speed = 0.0

            self.get_logger().info(
                f"收到指令: {cmd}  速度: {speed}  "
                f"backup: {self.backup_count}  stop: {self.stop_count}"
            )

        elif cmd == "report":
            self.handle_report()

        else:
            # 未知指令，比如 "bad"
            # 用 warn 级别打印，跟正常指令区分开
            self.get_logger().warn(f"收到未知指令: {cmd}")

    def handle_report(self):
       
        #处理 report 指令 —— 向 sum_server 请求统计
        if not self.client_.wait_for_service(timeout_sec=0.1):
            self.get_logger().info("等待服务上线")
            return

        # 构造请求
        request = AddTwoInts.Request()
        request.a = self.backup_count  # backup 次数
        request.b = self.stop_count    # stop 次数

        # 异步调用服务
        future = self.client_.call_async(request)

        # 给 future 注册完成回调
        future.add_done_callback(self.result_callback)

    def result_callback(self, future):
    
        try:
            # 获取响应对象
            response = future.result()

            # 打印响应结果
            self.get_logger().info(
                f"report 响应: a={self.backup_count} b={self.stop_count} sum={response.sum}"
            )

        except Exception as e:
            # 万一服务调用出错，打印错误信息，不影响节点继续运行
            self.get_logger().error(f"服务调用失败: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = CommandStat()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()