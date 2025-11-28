import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Float32MultiArray

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('subscriber_node')
        self.subscription = self.create_subscription(String, "health_topic", self.status_callback, 10 )
        self.subscription = self.create_subscription(Float32MultiArray, "status_topic", self.status_callback2, 10 )

        self.get_logger().info("Subscriber Node has started")

    def status_callback2(self, msg2):
        self.get_logger().info(f"Battery level is {msg2.data[0]} and Temperature is {msg2.data[1]}")
    def status_callback(self, msg1):
        self.get_logger().info(f"Battery level is {msg1.data}")


def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()