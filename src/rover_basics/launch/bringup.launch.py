from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rover_basics',
            executable='battery_publisher',
            name='battery_node',
            parameters=[{'drain_rate': 1.0}],
            output='screen',
        ),
        Node(
            package='rover_basics',
            executable='mode_server',
            name='mode_server',
            output='screen',
        ),
    ])