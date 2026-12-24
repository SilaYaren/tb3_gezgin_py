import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

def yaw_to_quaternion(yaw: float):
    h = yaw * 0.5
    return (0.0, 0.0, math.sin(h), math.cos(h))

class GezginParamReader(Node):
    def __init__(self):
        super().__init__('gezgin_node')
        self.declare_parameter('frame_id', 'map')
        self.declare_parameter('waypoints', [0.0, 0.0, 0.0])

def main(args=None):
    rclpy.init(args=args)
    n = GezginParamReader()
    frame_id = n.get_parameter('frame_id').value
    raw = n.get_parameter('waypoints').value
    pts = raw if (raw and isinstance(raw[0], (list, tuple))) else [
        [raw[i], raw[i + 1], raw[i + 2]] for i in range(0, len(raw) - 2, 3)
    ]
    nav = BasicNavigator()
    nav.waitUntilNav2Active()

    for i, pt in enumerate(pts[:5], start=1):
        x, y, yaw = float(pt[0]), float(pt[1]), float(pt[2])
        qx, qy, qz, qw = yaw_to_quaternion(yaw)
        g = PoseStamped()
        g.header.frame_id = frame_id
        g.header.stamp = nav.get_clock().now().to_msg()
        g.pose.position.x, g.pose.position.y = x, y
        g.pose.orientation.x, g.pose.orientation.y, g.pose.orientation.z, g.pose.orientation.w = qx, qy, qz, qw
        n.get_logger().info(f'Nokta {i}: ({x}, {y})')
        nav.goToPose(g)
        while not nav.isTaskComplete():
            rclpy.spin_once(n, timeout_sec=0.2)
        res = nav.getResult()
        n.get_logger().info(f'Nokta {i} sonuc: {res}')
    n.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
