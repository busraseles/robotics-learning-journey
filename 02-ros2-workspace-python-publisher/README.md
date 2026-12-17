# TASK 002 – ROS 2 Workspace & Python Publisher



## Project Overview



This project demonstrates the development of a custom ROS 2 Python publisher node that controls a simulated turtle using velocity commands.



The project focuses on ROS 2 workspace architecture, package development, publisher-subscriber communication, message frequency analysis and experimental validation.



## Technologies



- Ubuntu 24.04 LTS

- ROS 2 Jazzy

- Python 3

- rclpy

- geometry_msgs

- Turtlesim

- Colcon

- Git and GitHub



## Project Objectives



- Create and configure a ROS 2 workspace.

- Develop a custom ament_python package.

- Implement a Python publisher node.

- Publish velocity commands using Twist messages.

- Analyze publisher-subscriber communication.

- Measure and validate message publishing frequency.

- Investigate the effects of incorrect topic configuration.



## System Architecture



&#x20;   TurtleForward Node

&#x20;          |

&#x20;          | Publishes Twist messages

&#x20;          v

&#x20;   /turtle1/cmd_vel

&#x20;          |

&#x20;          | Subscribes

&#x20;          v

&#x20;   Turtlesim Node

&#x20;          |

&#x20;          v

&#x20;   Simulated Robot Movement



## Node Configuration



| Parameter | Value |

|---|---|

| Package Name | turtle_controller |

| Node Name | turtle_forward |

| Topic | /turtle1/cmd_vel |

| Message Type | geometry_msgs/msg/Twist |

| Queue Depth | 10 |

| Linear Velocity | 0.5 |

| Angular Velocity | 0.0 |

| Timer Period | 0.1 seconds |

| Target Frequency | 10 Hz |

| Measured Frequency | 9.999 Hz |



## Project Structure



&#x20;   02-ros2-workspace-python-publisher/

&#x20;   ├── README.md

&#x20;   ├── docs/

&#x20;   │   ├── concepts.md

&#x20;   │   └── experiment-results.md

&#x20;   ├── screenshots/

&#x20;   └── turtle_controller/

&#x20;       ├── package.xml

&#x20;       ├── setup.py

&#x20;       ├── setup.cfg

&#x20;       ├── resource/

&#x20;       ├── test/

&#x20;       └── turtle_controller/

&#x20;           ├── __init__.py

&#x20;           └── turtle_forward.py



## Build Instructions



From the TASK 002 project directory:



```bash

source /opt/ros/jazzy/setup.bash

mkdir -p \~/robot_ws/src

cp -r turtle_controller \~/robot_ws/src/

cd \~/robot_ws

colcon build --packages-select turtle_controller

source install/setup.bash

```



## Running the Project



### Terminal 1 – Start Turtlesim



```bash

source /opt/ros/jazzy/setup.bash

ros2 run turtlesim turtlesim_node

```



### Terminal 2 – Start the Publisher



```bash

source /opt/ros/jazzy/setup.bash

source \~/robot_ws/install/setup.bash

ros2 run turtle_controller turtle_forward

```



### Terminal 3 – Monitor the System



```bash

source /opt/ros/jazzy/setup.bash

ros2 node list

ros2 topic info /turtle1/cmd_vel

ros2 topic hz /turtle1/cmd_vel

```



Additional inspection commands:



```bash

ros2 topic echo /turtle1/cmd_vel

ros2 topic echo /turtle1/pose

```



## Experimental Results



### Experiment 1 – Angular Velocity Control



- Linear velocity: 0.5

- Angular velocity: 0.5

- Observation: The simulated turtle followed a circular trajectory.



### Experiment 2 – Publishing Frequency



| Timer Period | Expected Frequency | Measured Frequency |

|---|---|---|

| 0.1 seconds | 10 Hz | 9.999 Hz |

| 0.5 seconds | 2 Hz | 2.000 Hz |



Final 10 Hz measurement:



| Metric | Result |

|---|---|

| Average Rate | 9.999 Hz |

| Minimum Message Interval | 0.099 s |

| Maximum Message Interval | 0.101 s |

| Standard Deviation | 0.00049 s |

| Measurement Window | 54 |

| Relative Frequency Deviation | 0.01% |



The measured publishing frequency closely matched the expected frequency.



### Experiment 3 – Publishing Without a Subscriber



Turtlesim was stopped while the publisher remained active.



Results:



- Publisher count: 1

- Subscriber count: 0

- The publisher continued operating.

- A subsequent frequency measurement reported 2.000 Hz.



This experiment demonstrated that a ROS 2 publisher can operate independently of application subscribers.



### Experiment 4 – Incorrect Topic Configuration



The publisher topic was changed to:



&#x20;   /turtle1/wrong_cmd_vel



Results:



| Topic | Publishers | Subscribers |

|---|---|---|

| /turtle1/wrong_cmd_vel | 1 | 0 |

| /turtle1/cmd_vel | 0 | 1 |



The publisher and Turtlesim subscriber could not communicate because their topic names did not match.



The correct topic configuration was restored after the experiment.



## Learning Outcomes



- ROS 2 workspace architecture

- ROS 2 package development

- Python-based node implementation

- Publisher-subscriber communication

- Twist message structure

- Timer-based publishing

- Linear and angular velocity control

- Publishing frequency measurement

- ROS 2 command-line debugging

- Topic configuration and troubleshooting

- Open-loop robot control



## Current Limitations



- No sensor feedback

- No obstacle detection

- No closed-loop control

- No autonomous navigation

- Keyboard interruption handling requires improvement



## Conclusion



A custom ROS 2 Python publisher was successfully developed, built and tested using Turtlesim.



The experimental results validated the relationship between timer periods and publishing frequencies, demonstrated independent publisher operation and confirmed the importance of correct topic configuration.



This project establishes a foundation for more advanced robotics applications involving sensor feedback, motion control and autonomous navigation.



## Author



Busra Seles



Robotics & AI Engineering Learning Journey
