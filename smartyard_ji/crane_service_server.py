#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from smartyard_ji.srv import CraneCommand


class CraneServiceServer(Node):
    def __init__(self):
        super().__init__('crane_service_server')
        self.srv = self.create_service(
            CraneCommand,
            '/crane_command',
            self.command_callback
        )
        self.get_logger().info('Crane Service Server 준비 완료 (/crane_command).')

    def command_callback(self, request, response):
        cmd = request.command.upper()
        if cmd in ['LIFT', 'DROP']:
            response.success = True
            response.message = f'블록 {request.block_id}에 대해 {cmd} 작업 완료.'
            self.get_logger().info(response.message)
        else:
            response.success = False
            response.message = f'알 수 없는 명령: {request.command} (LIFT 또는 DROP 사용)'
            self.get_logger().warn(response.message)
        return response


def main(args=None):
    rclpy.init(args=args)
    node = CraneServiceServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
