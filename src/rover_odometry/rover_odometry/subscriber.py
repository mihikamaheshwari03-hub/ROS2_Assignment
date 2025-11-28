import rclpy
from rclpy.node import Node
from rover_interfaces.msg import RoverOdometry
import math

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('subscriber_node')
        self.subscription = self.create_subscription(RoverOdometry, "odometry_topic", self.status_callback, 10 )
        self.vx=0
        self.vy=0
        self.x=0
        self.y=0

        self.get_logger().info("Subscriber Node has started")

    def status_callback(self, msg):
        self.get_logger().info(f"Received odometry data: {msg}")
        self.get_logger().info(f"Rover ID: {msg.rover_id}, Orientation: {msg.orientation}, Linear Velocity: x={msg.linear_velocity.linear.x}, y={msg.linear_velocity.linear.y}, Angular Velocity: {msg.angular_velocity}")
        self.vx=msg.linear_velocity.linear.x*math.cos(msg.orientation)+msg.linear_velocity.linear.y*math.sin(msg.orientation)
        self.vy=msg.linear_velocity.linear.y*math.cos(msg.orientation)-msg.linear_velocity.linear.x*math.sin(msg.orientation)
        self.x=self.x + self.vx
        self.y=self.y + self.vy
        self.get_logger().info(f"Updated Position: x={self.x}, y={self.y}")
        if ((int(msg.linear_velocity.linear.x))^2+(int(msg.linear_velocity.linear.y))^2)>9:
            self.get_logger().warn("High Speed Alert!")

def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()