#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CmdVelPublisher(Node):
    def __init__(self):
        super().__init__('test_cmd_vel_pub')
     
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        
        self.timer = self.create_timer(0.1, self.publish_cmd)
        self.count = 0

    def publish_cmd(self):
        msg = Twist()
       
        msg.linear.x = 0.3 
        msg.angular.z = 0.5 if (self.count % 20 < 10) else -0.5 
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: linear={msg.linear.x:.2f}, angular={msg.angular.z:.2f}')
        self.count += 1

def main(args=None):
    rclpy.init(args=args)
    node = CmdVelPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()