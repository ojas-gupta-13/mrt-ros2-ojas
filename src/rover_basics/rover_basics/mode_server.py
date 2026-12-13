from rover_interfaces.srv import SetMode
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Server(Node):
    def __init__(self):
        super().__init__('ModeServer')
        self.srv = self.create_service(SetMode, 'set_mode', self.set_mode_callback)
        self.publisher_ = self.create_publisher(String, 'mode', 10)
        self.current_mode = "IDLE"
        timer_period= 1
        self.timer = self.create_timer (timer_period, self.publish_mode)


    def set_mode_callback(self, request, response):
        self.current_mode = request.mode
        response.success = True
        response.message = 'The mode has been changed to: "%s"' %self.current_mode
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






