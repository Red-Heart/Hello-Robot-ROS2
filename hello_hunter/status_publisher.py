import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SystemStatusPublisher(Node):

    def __init__(self):
        super().__init__('system_status_publisher')

        self.publisher_ = self.create_publisher(String, '/system_status', 10)

        self.timer = self.create_timer(1.0, self.publish_status)

        self.count = 0

    def publish_status(self):
        msg = String()
        msg.data = "Hello Robot"
        self.publisher_.publish(msg)

        self.get_logger().info(f"Publishing: {msg.data}")

        self.count += 1


def main(args=None):
    rclpy.init(args=args)

    node = SystemStatusPublisher()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()