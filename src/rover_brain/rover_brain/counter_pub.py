import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
qos_profile = QoSProfile(
    depth=10,
    reliability=ReliabilityPolicy.BEST_EFFORT
)
from std_msgs.msg import Int32

class counter_publisher(Node):
    def __init__(self):
            super().__init__('counter_publisher')
            self.publisher_ = self.create_publisher(Int32,"counter", qos_profile)
            self.counter = 1
            self.timer= self.create_timer(0.01, self.timer_callback)

    def timer_callback(self):
        msg = Int32()
        msg.data = self.counter
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.counter+=1

def main(args=None):
    rclpy.init(args=args)

    CounterPublisher = counter_publisher()

    rclpy.spin(CounterPublisher)

    CounterPublisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
    
