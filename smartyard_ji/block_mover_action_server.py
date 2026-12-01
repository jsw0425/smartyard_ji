#!/usr/bin/env python3
import time
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from smartyard_ji.action import MoveBlock


class BlockMoverActionServer(Node):
    def __init__(self):
        super().__init__('block_mover_action_server')
        self._action_server = ActionServer(
            self,
            MoveBlock,
            '/move_block',
            self.execute_callback
        )
        self.get_logger().info('Block Mover Action Server 준비 완료 (/move_block).')

    def execute_callback(self, goal_handle):
        self.get_logger().info(
            f'블록 {goal_handle.request.block_id} 이동 시작 -> 목표: ({goal_handle.request.target_x}, {goal_handle.request.target_y})'
        )

        feedback_msg = MoveBlock.Feedback()
        steps = 5
        for i in range(1, steps + 1):
            feedback_msg.current_x = goal_handle.request.target_x * (i / steps)
            feedback_msg.current_y = goal_handle.request.target_y * (i / steps)
            feedback_msg.progress_percent = i * 20
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'진행률: {feedback_msg.progress_percent}%')
            time.sleep(1.0)

        goal_handle.succeed()

        result = MoveBlock.Result()
        result.success = True
        result.final_x = goal_handle.request.target_x
        result.final_y = goal_handle.request.target_y
        self.get_logger().info('블록 이동 완료!')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = BlockMoverActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

