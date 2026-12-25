from pathlib import Path
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    path = Path(__file__).resolve().parents[1]/'third_party/joel_pidog_ros2/pidog_description/urdf/pidog.urdf'
    return LaunchDescription([Node(package='robot_state_publisher',
        executable='robot_state_publisher',namespace='habitat',
        parameters=[{'robot_description':path.read_text(),'frame_prefix':'habitat/'}])])
