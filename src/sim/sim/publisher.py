import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PointStamped
import math

def calc_distance(ball_1, ball_2):
    dist = math.sqrt(((ball_1.point.x -ball_2.point.x )**2) + ((ball_1.point.y - ball_2.point.y)**2))
    return dist

class Publisher(Node):
    
    def __init__(self):
    
        super().__init__('publish')
        
        self.pub1 = self.create_publisher(PointStamped,'draw1',10)
        self.pub2 =self.create_publisher(PointStamped,'draw2',10)
        self.timer = self.create_timer(0.5,self.timer_callback)
    

    def timer_callback(self):
        ball_1 = PointStamped()
        ball_2 = PointStamped()

        ball_1.header.frame_id = 'map'
        ball_1.header.stamp = self.get_clock().now().to_msg()
        ball_1.point.x = 1.0
        ball_1.point.y = 0.0
        ball_1.point.z = 0.0

        ball_2.header.frame_id = 'map'
        ball_2.header.stamp = self.get_clock().now().to_msg()
        ball_2.point.x = 2.0
        ball_2.point.y = 1.0
        ball_2.point.z = 0.0
        

        self.pub1.publish(ball_1)
        self.pub2.publish(ball_2)

        dist = calc_distance(ball_1,ball_2)
        self.get_logger().info(f"Distance: {dist}")      
    

def main():

    rclpy.init()
    publisher = Publisher()
    rclpy.spin(publisher)
    publisher.destroy_node()
    rclpy.shutdown()
    


if __name__ == '__main__':
    main()