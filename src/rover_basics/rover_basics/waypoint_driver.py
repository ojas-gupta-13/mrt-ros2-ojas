import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

class waypoint_driver(Node):
    def __init__(self):
        super().__init__('waypoint_driver')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.subscriber = self.create_subscription(Odometry, 'odom', self.callback, 10)

    def callback(self, msg):
        x = msg.pose.pose.position.x
        y=msg.pose.pose.position.y
        z=msg.pose.pose.position.z
        q = msg.pose.pose.orientation
        yaw = math.atan2(2*(q.w*q.z + q.x*q.y), 1 - 2*(q.y*q.y + q.z*q.z))
        self.get_logger().info(f'x={x:.2f}, y={y:.2f}, yaw={math.degrees(yaw):.1f} deg')
        msg1 = Twist()
        if x>=-0.1 and x<2 and y>-0.1 and y<0.1 and yaw>-0.05 and yaw <0.05:
            msg1.linear.x= 0.5
            self.publisher_.publish(msg1)
            return

        if x>=2 and y>-0.1 and y<0.1 and yaw <1.57079:
            msg1.angular.z = 0.5
            self.publisher_.publish(msg1)
            return

        if x>1.9 and x<2.1 and y>-0.1 and y<2 and yaw>1.52 and yaw<1.62:
            msg1.linear.x= 0.5
            self.publisher_.publish(msg1)
            return

        if y>=2 and x>1.9 and x<2.1 and yaw>1.52 and yaw<3.1415:
            msg1.angular.z = 0.5
            self.publisher_.publish(msg1)
            return

        if x<2.1 and x>0 and y>1.9 and y<2.1 and (yaw>3.09 or yaw<-3.09):
            msg1.linear.x = 0.5
            self.publisher_.publish(msg1)
            return

        if x<=0 and y>1.9 and y<2.1 and (yaw>3.09 or yaw<-1.5708):
            msg1.angular.z = 0.5
            self.publisher_.publish(msg1)
            return

        if x>-0.1 and x<0.1 and y<2.1 and y>0 and yaw>-1.62 and yaw<-1.52:
            msg1.linear.x = 0.5
            self.publisher_.publish(msg1)
            return
        self.publisher_.publish(msg1)
        return


def main(args=None):
    rclpy.init(args=args)
    node = waypoint_driver()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()