from rover_interfaces.srv import SetMode
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Float32
from geometry_msgs.msg import Twist

class Server(Node):
    def __init__(self):
        super().__init__('ModeServer')
        self.srv = self.create_service(SetMode, 'set_mode', self.set_mode_callback)
        self.publisher_ = self.create_publisher(String, 'mode', 10)
        self.publisher1 = self.create_publisher(Twist, 'cmd_vel', 10)
        self.current_mode = "IDLE"
        timer_period= 1
        self.timer1 = self.create_timer (timer_period, self.publish_mode)
        self.subscriber1 = self.create_subscription(Float32, 'battery', self.battery_update, 10 )
        self.subscriber2 = self.create_subscription(Twist, 'cmd_vel', self.callback, 10 )
        self.battery = 100.0
        self.timer2 = self.create_timer (0.01, self.check)
        self.last_timestamp = self.get_clock().now()

    def battery_update(self, msg1):
        self.battery = msg1.data
        if self.battery < 10.0 :
            self.current_mode = "SAFE"
            self.get_logger().info('The mode has been changed to "SAFE" due to low battery')
            return
        else:
            return

    def callback(self, msg2):
        self.last_timestamp = self.get_clock().now()

    def check(self):
        if ((self.get_clock().now() - self.last_timestamp).nanoseconds / 1e9 > 0.5) and self.current_mode == "MANUAL":
            self.current_mode = "SAFE"
            self.publisher1.publish(Twist())
            self.get_logger().info('The mode has been changed to "SAFE"')
            return
        else:
            return

    def set_mode_callback(self, request, response):
        if request.mode == "SAFE":
            self.current_mode = request.mode
            response.success = True
            response.message = 'The mode has been changed to: "%s"' %self.current_mode
            return response

        if request.mode == "IDLE" and self.current_mode =="SAFE" and self.battery > 15.0:
            self.current_mode = request.mode
            response.success = True
            response.message = 'The mode has been changed to: "%s"' %self.current_mode
            return response

        if request.mode == "MANUAL" and (self.current_mode=="IDLE" or self.current_mode== "AUTONOMOUS") :
            self.current_mode = request.mode
            response.success = True
            response.message = 'The mode has been changed to: "%s"' %self.current_mode
            return response

        if request.mode == "AUTONOMOUS" and (self.current_mode=="IDLE" or self.current_mode== "MANUAL") :
            self.current_mode = request.mode
            response.success = True
            response.message = 'The mode has been changed to: "%s"' %self.current_mode
            return response

        response.success = False
        response.message = 'Not Allowed'
        return response

    def publish_mode(self):
        msg = String()
        msg.data = self.current_mode
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)

    Server1 = Server()

    rclpy.spin(Server1)

    Server1.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()






