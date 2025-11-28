import launch
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rover_status',
            executable='publisher',
            name='publisher_node',
            output='screen'
        ),
        Node(
            package='rover_status',
            executable='subscriber',
            name='subscriber_node',
            output='screen'
        ),
        Node(
            package='rover_status',
            executable='publisher2',
            name='health_monitor_node',
            output='screen'
        ),
        
    ])
