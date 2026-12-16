import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
qos_profile = QoSProfile(
    depth=10,
    reliability=ReliabilityPolicy.BEST_EFFORT
)
from std_msgs.msg import Int32

class counter_subscriber(Node):
    def __init__(self):
            super().__init__('counter_subscriber')
            self.publisher_= self.create_publisher(Int32, "missing_nos",10)
            self.subscription = self.create_subscription(
            Int32,
            'counter',
            self.listener_callback,
            qos_profile)
            self.subscription
            self.timer = self.create_timer(30, self.timer_callback)
            self.missing_numbers= 0
            self.current_no = 0

    def listener_callback (self, msg):
          self.temp = msg.data
          self.missing_numbers += (self.temp - self.current_no -1)
          self.current_no = self.temp

    def timer_callback(self):
          msg1 = Int32()
          msg1.data = self.missing_numbers
          self.publisher_.publish(msg1)
          self.get_logger().info('Publishing: "%s"' % msg1.data)
          self.missing_numbers=0

def main(args=None):
    rclpy.init(args=args)

    CounterSubscriber = counter_subscriber()

    rclpy.spin(CounterSubscriber)

    CounterSubscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
    
