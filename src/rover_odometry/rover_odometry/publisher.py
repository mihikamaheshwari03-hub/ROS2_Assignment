#!/usr/bin/env python3
import rclpy
import random
from rclpy.node import Node
from rover_interfaces.msg import RoverOdometry

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node')
        self.publisher_ = self.create_publisher(RoverOdometry, 'odometry_topic', 10)
        

        self.timer = self.create_timer(1.0, self.publish_value)  #
        

    def publish_value(self):
        msg = RoverOdometry()
        msg.rover_id=2745
        msg.orientation=float(0)
        msg.linear_velocity.linear.x=float(random.randrange(0,4))
        msg.linear_velocity.linear.y=float(random.randrange(0,4))
        msg.angular_velocity=float(random.randrange(0,6))
        
        self.publisher_.publish(msg)
        self.get_logger().info(f"Publishing: {msg}")

def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()