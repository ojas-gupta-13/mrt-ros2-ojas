from rover_interfaces.srv import SetMode
import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool

class Server(Node):
    def __init__(self):
        super().__init__('ModeServer')
        self.srv = self.create_service(SetMode, 'set_mode', self.on_set_mode)
        self.subscription = self.create_subscription(
            Bool,
            'health_status',
            self.listener_callback,
            10)
        self.mode = "IDLE"
        self.result = False

    def on_set_mode(self, request, response):
        if request.mode == "AUTONOMOUS":
            if(not self.result):
                response.success = False
                response.message = "self check failed"
                return response
        self.mode = request.mode
        response.success = True
        response.message = f"mode is now {self.mode}"
        return response


    def listener_callback(self,msg):
        self.result = msg.data

def main(args=None):
    rclpy.init(args=args)

    Server1 = Server()
    rclpy.spin(Server1)

    Server1.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()



        