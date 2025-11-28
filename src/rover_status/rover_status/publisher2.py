#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Float32

class HealthMonitorNode(Node):
    def __init__(self):
        super().__init__('health_monitor_node')
        self.publisher_ = self.create_publisher(String, 'health_topic', 10)
        self.subscription = self.create_subscription(Float32, "battery_level", self.battery_callback, 10)
        self.timer = self.create_timer(1.0, self.publish_health_status)  # 1 Hz

        self.battery_level = None  

        self.get_logger().info("Health Monitor Node has started.")

    def battery_callback(self, msg2):
        
        self.battery_level = msg2.data
        self.get_logger().info(f"Battery level updated: {self.battery_level}")

    def publish_health_status(self):
        msg = String()
        if self.battery_level is not None:
            if self.battery_level > 75:
                msg.data = "healthy"
            elif self.battery_level > 30:
                msg.data = "critical"
            else:
                msg.data = "warning"
            self.publisher_.publish(msg)
            self.get_logger().info(f"Publishing health status: {msg}")


def main(args=None):
    rclpy.init(args=args)
    node = HealthMonitorNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()

