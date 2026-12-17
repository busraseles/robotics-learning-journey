# TASK 001 – ROS 2 Core Concepts

## 1. ROS 2
ROS 2 is a robotics middleware that enables communication between different software components in a robot system.

## 2. Node
A node is an independent executable program responsible for a specific task.

## 3. Topic
A topic is a named communication channel used by nodes to exchange messages.

## 4. Publisher
A publisher sends messages to a topic.

## 5. Subscriber
A subscriber receives messages from a topic.

## 6. Message
A message is a structured data format exchanged between ROS 2 nodes.

## 7. Twist
Twist is a message type containing linear and angular velocity information.

- linear.x: Forward and backward velocity.
- angular.z: Rotation around the Z-axis.

## 8. Service
A service provides request-response communication between ROS 2 nodes.

## 9. Pose
Pose describes the position and orientation of a robot.

Turtlesim pose values:

- x: Horizontal position.
- y: Vertical position.
- theta: Orientation angle.

## 10. Teleoperation
Teleoperation means controlling a robot remotely using an input device such as a keyboard.

## 11. RQt Graph
RQt Graph visualizes ROS 2 nodes and their communication connections.

## 12. ROS 2 CLI

| Command | Purpose |
|---|---|
| ros2 node list | Lists active nodes |
| ros2 topic list | Lists available topics |
| ros2 topic echo | Displays topic messages |
| ros2 topic info | Shows topic communication details |
| ros2 service list | Lists available services |
| ros2 service call | Sends a service request |
| ros2 run | Executes a ROS 2 node |
