from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    ld = LaunchDescription()

    publisher_node =  Node(
        
        package = 'sim',
        executable= 'publisher',
        name = 'publisher',
        output = 'screen',
        )

    rviz = Node(
        package = 'rviz2',
        executable= 'rviz2',
        name = 'rviz2',
        output = 'screen',
        )
    ld.add_action(publisher_node)
    ld.add_action(rviz)
    
    return ld