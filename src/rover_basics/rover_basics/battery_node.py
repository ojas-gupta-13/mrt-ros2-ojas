import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32

class battery_percentage_publisher(Node):
    def __init__(self):
        super().__init__('battery_percentage_publisher')
        self.publisher_ = self.create_publisher(Float32, 'battery', 10)
        self.declare_parameter('drain_rate', 1.0)
        timer1_period = 10.0
        timer2_period = 0.5
        self.timer1 = self.create_timer(timer1_period, self.update_battery)
        self.timer2 = self.create_timer(timer2_period, self.publish_battery)
        self.battery_percentage = 100.0

    def update_battery(self):
        self.battery_percentage -= self.get_parameter('drain_rate').value

    def publish_battery(self):
        msg = Float32()
        msg.data = self.battery_percentage
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)

def main(args=None):
    rclpy.init(args=args)

    BatteryPublisher = battery_percentage_publisher()

    rclpy.spin(BatteryPublisher)

    BatteryPublisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()