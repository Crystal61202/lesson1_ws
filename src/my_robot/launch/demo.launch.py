from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Node demo của ROS 2
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim'
        ),
        # Node talker do bạn viết ở my_package
        Node(
            package='my_package',
            executable='talker',
            name='talker'
        ),
    ])

