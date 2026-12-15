import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool

class HealthNode(Node):
    def __init__(self):
        super().__init__("health_node")
        self.publisher_ = self.create_publisher(Bool, 'health_status', 10)
        self.timer = self.create_timer(0.1, self.publish_health_status)

    def publish_health_status(self):
        msg = Bool()
        msg.data = True
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)

    HealthNodePublisher = HealthNode()
    rclpy.spin(HealthNodePublisher)

    HealthNodePublisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
