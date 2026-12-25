"""Feed this adapter inside the existing sensor owner. Never initialize a second HAT."""
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from pidog import Pidog as SunFounderDog
import numpy as np
import imufusion
from pose import Timeline, transform
from light import Field

class PiDog:
    def __init__(self, boot, sensor_to_base, gyro_scale, accel_scale, gyro_bias):
        self.poses = Timeline()
        self.field = Field(boot)
        self.axes = transform(sensor_to_base)[:3,:3]
        self.gyro_scale,self.accel_scale = gyro_scale,accel_scale
        self.bias = np.array(gyro_bias)
        self.ahrs = imufusion.Ahrs()
        self.last = None

    def sample(self,dog: "SunFounderDog",t,joints,settled,position=(0,0,0)):
        # SunFounder Pidog SH3001 cache. t is acquisition time in seconds.
        g = self.axes@((np.array(dog.gyroData,float)-self.bias)*self.gyro_scale)
        a = self.axes@(np.array(dog.accData,float)*self.accel_scale)
        if not np.isfinite([*g,*a,t]).all(): raise ValueError('Bad IMU sample')
        if self.last is not None:
            dt = t-self.last
            if not 0<dt<=.1: raise ValueError('IMU discontinuity; re-register attitude')
            self.ahrs.set_sample_period(dt)
            self.ahrs.update_no_magnetometer(g,a)
        self.last = t
        self.poses.push(t,self.ahrs.get_quaternion().copy(),joints,position,settled)

    def sniff(self,t,rgb,K,utc,metadata=None):
        return self.field.capture('PiDog',utc,self.poses.exposure(t),rgb,K,
                                  dict(metadata or {},monotonic=t))
