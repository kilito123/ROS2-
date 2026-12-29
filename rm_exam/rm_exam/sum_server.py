import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class SumServer(Node):
    #加法服务节点
    def __init__(self):
        super().__init__("sum_server")
        self.service_ = self.create_service(
            AddTwoInts, "/add_two_ints_srv", self.handle_request
        )

        # 启动日志
        self.get_logger().info("sum_server 已启动，等待请求...")

    def handle_request(self, request, response):
        # 取出请求中的两个参数
        a = request.a
        b = request.b
        # 计算和
        response.sum = a + b

        # 打印日志，方便调试时确认收到请求了
        self.get_logger().info(f"收到请求: a={a} b={b}  返回 sum={response.sum}")

        # 返回响应给客户端
        return response


def main(args=None):
    rclpy.init(args=args)
    node = SumServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()