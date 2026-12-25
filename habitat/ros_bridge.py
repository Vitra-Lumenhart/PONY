"""ROS 2 optional adapter, publish settled anatomical command estimates."""
from pose import JOINTS, URDF
import numpy as np

def description():
    return URDF.read_text()

def publisher(node):
    from sensor_msgs.msg import JointState
    output = node.create_publisher(JointState,'joint_states',10)
    def send(stamp,radians):
        if len(radians)!=3 or not np.isfinite(radians).all():
            raise ValueError('Expected pitch, roll, yaw')
        msg = JointState()
        msg.header.stamp = stamp
        msg.name = list(JOINTS)
        msg.position = list(map(float,radians))
        output.publish(msg)
    return send
