import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/ubuntu/Documents/grasp/ros2_moveit2_ur5e_grasp/install/octo_bringup'
