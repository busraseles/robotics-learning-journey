# ROS 2 – Experimental Results

## Experiment 1 – Angular Velocity Control

### Objective
Investigate the effect of angular velocity on robot movement.

### Configuration

| Parameter | Initial Value | Modified Value |
|---|---|---|
| linear.x | 0.5 | 0.5 |
| angular.z | 0.0 | 0.5 |

### Observation
The turtle changed from straight-line movement to a circular trajectory.

### Conclusion
Linear velocity controls forward movement, while angular velocity controls rotation.

---

## Experiment 2 – Publishing Frequency

### Objective
Analyze the relationship between timer period and message frequency.

### Experimental Results

| Timer Period | Expected | Measured |
|---|---|---|
| 0.1 s | 10 Hz | 9.999 Hz |
| 0.5 s | 2 Hz | 2.000 Hz |

### Final 10 Hz Measurement

| Metric | Result |
|---|---|
| Average Rate | 9.999 Hz |
| Minimum Interval | 0.099 s |
| Maximum Interval | 0.101 s |
| Standard Deviation | 0.00049 s |
| Measurement Window | 54 |
| Relative Deviation | 0.01% |

### Conclusion
Publishing frequency is inversely proportional to the timer period. Changing the timer period does not directly change the commanded velocity.

---

## Experiment 3 – Publisher Without Subscriber

### Objective
Determine whether a publisher continues operating without an application subscriber.

### Procedure
The Turtlesim node was stopped while the custom publisher remained active.

### Results

| Metric | Result |
|---|---|
| Publisher Count | 1 |
| Subscriber Count | 0 |
| Publisher Status | Active |
| Subsequent Frequency Measurement | 2.000 Hz |

The frequency measurement tool created a temporary subscriber.

### Conclusion
A ROS 2 publisher can continue operating independently of application subscribers.

---

## Experiment 4 – Incorrect Topic Name

### Objective
Investigate the importance of matching topic names.

### Modified Topic

/turtle1/wrong_cmd_vel

### Results

| Topic | Publishers | Subscribers |
|---|---|---|
| /turtle1/wrong_cmd_vel | 1 | 0 |
| /turtle1/cmd_vel | 0 | 1 |

### Conclusion
Nodes cannot exchange messages through different topic names, even when their message types are compatible.

---

## Final Configuration

| Parameter | Value |
|---|---|
| Topic | /turtle1/cmd_vel |
| Timer Period | 0.1 s |
| Linear Velocity | 0.5 |
| Angular Velocity | 0.0 |
| Measured Frequency | 9.999 Hz |
| Build Status | Successful |

## Overall Conclusion

All four experiments were completed successfully.

The results demonstrated the fundamental principles of ROS 2 publisher-subscriber communication, velocity control, timer-based publishing and topic configuration.

The original publisher configuration was restored and the final publishing frequency was experimentally verified.
