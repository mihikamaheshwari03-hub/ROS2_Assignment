#!/usr/bin/env python3
import rclpy
import random
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
from std_msgs.msg import Float32

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node')
        self.publisher_ = self.create_publisher(Float32MultiArray, 'status_topic', 10)
        self.publisher_battery_ = self.create_publisher(Float32, 'battery_level', 10)

        self.timer = self.create_timer(1.0, self.publish_value)  # 1 Hz
        self.get_logger().info("Publisher Node has started.")

    def publish_value(self):
        msg1=Float32MultiArray()
        battery_level=float(random.randrange(0,100))
        temperature=float(random.randrange(-20,80))

        msg1.data=[battery_level,temperature]
        
        self.publisher_.publish(msg1)

        msg2=Float32()
        msg2.data=battery_level
        self.publisher_battery_.publish(msg2)

        self.get_logger().info(f"Publishing: {msg1.data} and Battery Level: {msg2.data}")

def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()