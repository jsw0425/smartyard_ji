#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from smartyard_ji.msg import BlockStatus


class YardMonitorSubscriber(Node):
    def __init__(self):
        super().__init__('yard_monitor_sub')
        self.subscription = self.create_subscription(
            BlockStatus,
            '/block_status',
            self.listener_callback,
            10
        )
        self.get_logger().info('SmartYard Monitor Subscriber 시작됨.')

    def listener_callback(self, msg):
        status = '정상' if msg.crane_temp < 65.0 else '과열 주의!'
        self.get_logger().info(
            f'수신 -> 구역:{msg.yard_zone}, 블록:{msg.block_id}, 온도:{msg.crane_temp}°C ({status})'
        )


def main(args=None):
    rclpy.init(args=args)
    node = YardMonitorSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
