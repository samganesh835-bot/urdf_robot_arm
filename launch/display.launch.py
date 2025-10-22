from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
import os

def generate_launch_description():
    urdf_path = os.path.join(
        os.getenv('HOME'), 'ros2_ws', 'src', 'urdf_robot', 'urdf', 'simple_bot.urdf'
    )

    return LaunchDescription([
        ExecuteProcess(
            cmd=['rviz2', '-d', os.path.join(os.getenv('HOME'), 'ros2_ws', 'src', 'urdf_robot', 'urdf', 'simple_bot.urdf')],
            output='screen'
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='state_publisher',
            arguments=[urdf_path]
        ),
    ])
