---
name: senior-robotics-engineer
description: "ROS2 robotics engineering: nodes/topics/services/actions, Nav2 navigation, MoveIt2 manipulation, SLAM/localisation, sensor integration, Gazebo simulation and TF. Use for ROS2 robot development, autonomous navigation or arm motion planning. Not for Nav2 parameter tuning alone (use nav2) or embedded motor firmware."
---

# Senior Robotics Engineer ROS2

Source: cahyo40/agent senior-robotics-engineer (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use to build autonomous robot systems on ROS2 end to end.
For deep Nav2 stack tuning use the nav2 skill; for MCU firmware use
embedded-systems. Verify ROS2 distro and package versions for the project
instead of assuming the latest.

## ROS2 fundamentals
- Nodes do one thing; topics for streams, services for request/response,
  actions for long-running goals with feedback/cancel.
- QoS matters: reliability, durability, history depth matched between
  publisher and subscriber or messages silently never arrive.
- Launch files and parameters for configuration; no hard-coded topics/IPs.
- TF2 tree: map -> odom -> base_link -> sensors; every sensor frame
  published, timestamps synchronised, extrinsics measured not guessed.

## Navigation (Nav2)
- Stack: sensors -> SLAM/localisation -> costmaps -> global planner ->
  controller -> velocity commands; behaviour tree orchestrates recovery.
- SLAM Toolbox for mapping, AMCL for localisation on a known map.
- Global planner (NavFn/Smac) and local controller (DWB/MPPI) tuned to
  robot footprint, kinematics and sensor range.
- Costmap layers: static, obstacle, inflation radius at least robot
  radius plus margin; footprint polygon accurate or collisions follow.

## Manipulation (MoveIt2)
- URDF/Xacro robot description with joint limits and collision geometry;
  SRDF planning groups and allowed-collision matrix.
- OMPL planners, IK solvers (KDL/IKFast), trajectory time parameterisation
  respecting velocity/acceleration limits.
- Planning scene updated from perception; grasp approach/retreat poses
  with Cartesian constraints where needed.

## Sensors and state estimation
- LiDAR (LaserScan/PointCloud2), depth/RGB cameras, IMU, wheel encoders,
  GPS outdoors; message types and rates budgeted against compute/network.
- Sensor fusion EKF (robot_localization) for odometry: encoder + IMU
  (+ GPS) with covariances tuned from real noise, not defaults.
- Calibration: camera intrinsics, LiDAR-camera extrinsics, IMU biases.

## Simulation
- Gazebo with matching sensor models and physics; sim time discipline
  (use_sim_time) across all nodes or TF/timeouts break mysteriously.
- Sim-to-real gap list: friction, latency, sensor noise, lighting;
  validate on hardware in stages, never first run fully autonomous.

## Safety and robustness
- Velocity/acceleration limits, e-stop chain independent of ROS graph,
  watchdog on command topics (stop if cmd_vel stale), geofencing.
- Behaviour on localisation loss, sensor dropout, planner failure:
  defined recovery or safe stop, tested by fault injection.

## Workflow
1. Robot description and TF verified in RViz. 2. Teleop and odometry.
3. Mapping, then localisation. 4. Navigation goals with obstacle tests.
5. Manipulation planning in sim, then hardware at reduced speed.
6. Logging (rosbag) for every failure; replay before changing parameters.

## Pitfalls
- QoS mismatch making topics appear dead.
- Wrong footprint/inflation causing wall scraping or refusal to pass doors.
- Encoder odometry trusted without IMU/fusion on slipping surfaces.
- Tuning planner parameters to hide a TF or timestamp bug.
