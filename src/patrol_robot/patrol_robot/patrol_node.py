import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
import time
import datetime


class PatrolNode(Node):

    def __init__(self):
        super().__init__('patrol_node')

        self.client = ActionClient(self, NavigateToPose, 'navigate_to_pose')

        self.waypoints = [
            (1.47, 1.07),
            (2.3, 1.05),
            (3.20, -0.10),
            (2.0, 2.20),
            (1.85, -1.34)
        ]

        self.index = 0
        self.returning_to_start = False

        self.get_logger().info("Waiting for Nav2 server...")
        self.client.wait_for_server()

        self.send_goal()

    def send_goal(self):
        x, y = self.waypoints[self.index]

        goal_msg = NavigateToPose.Goal()

        pose = PoseStamped()
        pose.header.frame_id = 'map'
        pose.header.stamp = self.get_clock().now().to_msg()

        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.orientation.w = 1.0

        goal_msg.pose = pose

        self.get_logger().info(f"Going to waypoint {self.index}: ({x}, {y})")

        send_goal_future = self.client.send_goal_async(goal_msg)
        send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().warn("Goal rejected. Retrying...")
            time.sleep(2)
            self.send_goal()
            return

        self.result_future = goal_handle.get_result_async()
        self.result_future.add_done_callback(self.result_callback)

    def result_callback(self, future):
        result = future.result()
        status = result.status

        x, y = self.waypoints[self.index]

        if status != 4:
            self.get_logger().warn(f"Failed to reach waypoint {self.index}. Retrying...")
            time.sleep(2)
            self.send_goal()
            return

        now = datetime.datetime.now()
        log_msg = f"{now} → Reached waypoint {self.index}: ({x}, {y})"
        self.get_logger().info(log_msg)

        with open('/tmp/patrol_log.txt', 'a') as f:
            f.write(log_msg + "\n")

        # --------- MAIN LOGIC CHANGE ---------

        if not self.returning_to_start:
            self.index += 1

            if self.index >= len(self.waypoints):
                self.get_logger().info("Patrol complete. Returning to start...")
                self.returning_to_start = True
                self.index = 0  # go back to first waypoint
        else:
            self.get_logger().info("Returned to start. Patrol finished.")
            return  # STOP execution completely

        time.sleep(2)
        self.send_goal()


def main(args=None):
    rclpy.init(args=args)
    node = PatrolNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()