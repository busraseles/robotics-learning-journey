# ROS 2 – Core Concepts

## 1. Workspace

A directory that contains ROS 2 packages, source code and build outputs.

- src: Source packages.
- build: Intermediate build files.
- install: Installed packages and executables.
- log: Build logs.

## 2. Package

A modular unit that contains source code, configuration files, dependencies and executable nodes.

## 3. Node

An independent computational unit responsible for a specific task within a ROS 2 system.

## 4. Topic

A named communication channel used to exchange messages between nodes.

## 5. Publisher

A component that sends messages to a specific topic.

## 6. Subscriber

A component that receives messages from a specific topic.

## 7. Message

A strongly typed data structure used for communication between ROS 2 nodes.

## 8. Twist Message

A message type used to represent linear and angular velocity.

- linear.x: Forward and backward velocity.
- angular.z: Rotational velocity around the Z-axis.

## 9. Timer

A mechanism that executes a callback periodically.

Frequency = 1 / Timer Period

Experimental measurements:

- 0.1 seconds: 9.999 Hz
- 0.5 seconds: 2.000 Hz

## 10. Callback

A function executed when a specific event occurs, such as a timer expiration or message reception.

## 11. Colcon

A command-line tool used to build ROS 2 workspaces and packages.

## 12. Ament Python

A ROS 2 build type used for Python-based packages.

## 13. Entry Point

A configuration that connects an executable name to a Python function, allowing execution through ros2 run.

## 14. Queue Depth

A QoS setting that determines the number of messages retained in the history queue when using the KEEP_LAST policy.

## 15. Open-Loop Control

A control method that generates commands without using feedback to correct the system's behavior.

The turtle_forward node uses open-loop control.

## 16. Topic Matching

Publishers and subscribers must use matching topic names, compatible message types and compatible QoS settings to communicate.

## 17. ROS 2 CLI Commands

| Command | Purpose |
|---|---|
| ros2 node list | List active nodes |
| ros2 topic list | List available topics |
| ros2 topic info | Inspect topic information |
| ros2 topic echo | Display published messages |
| ros2 topic hz | Measure message reception frequency |
| ros2 run | Execute a package executable |
| ros2 service call | Send a service request |
| colcon build | Build workspace packages |
| source install/setup.bash | Load the workspace environment |
