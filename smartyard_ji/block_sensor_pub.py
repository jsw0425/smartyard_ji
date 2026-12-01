#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from smartyard_ji.msg import BlockStatus
import random


class BlockSensorPublisher(Node):
    def __init__(self):
        super().__init__('block_sensor_pub')

        # Parameter 선언
        self.declare_parameter('publish_rate', 1.0)
        self.declare_parameter('yard_zone', 'DOCK_A')

        self.publisher_ = self.create_publisher(BlockStatus, '/block_status', 10)

        rate = self.get_parameter('publish_rate').get_parameter_value().double_value
        self.timer = self.create_timer(1.0 / rate, self.timer_callback)
        self.get_logger().info('SmartYard Block Sensor Publisher 시작됨.')

    def timer_callback(self):
        zone = self.get_parameter('yard_zone').get_parameter_value().string_value

        msg = BlockStatus()
        msg.block_id = 'BLK-101'
        msg.yard_zone = zone
        msg.x = round(random.uniform(10.0, 50.0), 2)
        msg.y = round(random.uniform(5.0, 30.0), 2)
        msg.crane_temp = round(random.uniform(35.0, 75.0), 1)
        msg.is_loaded = True

        self.publisher_.publish(msg)
        self.get_logger().info(
            f'[{msg.yard_zone}] {msg.block_id} 위치:({msg.x}, {msg.y}), 온도:{msg.crane_temp}°C'
        )


def main(args=None):
    rclpy.init(args=args)
    node = BlockSensorPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
