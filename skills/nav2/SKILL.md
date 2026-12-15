---
name: nav2
description: "Bring up and tune the ROS2 Nav2 stack: behaviour trees, costmap layers, planner/controller/smoother servers, AMCL vs slam_toolbox localisation, waypoint following and diagnosing a robot that will not move to goal. Use for Nav2 configuration or navigation failures. Not for ROS2 basics/TF teaching, Gazebo simulation setup, or arm manipulation."
---

# Nav2 Navigation Tuning

Source: robium-ai/nav2 via SkillMD (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use once the robot platform and ROS2 distro are chosen and the task is
mobile-base navigation. Cross-references: ROS2 substrate (workspaces,
colcon, QoS, launch, TF2 concepts) belongs to a ros2 skill; simulation to
gazebo; visualisation to RViz/Foxglove; manipulation to MoveIt/LeRobot.
Config targets a stated distro (e.g. Jazzy LTS): verify package
availability for the distro instead of copying parameters across releases.
Never write Nav2 parameter defaults or plugin names from memory: check
current docs for the distro in use.

## First checks when the robot will not move
1. TF chain map -> odom -> base_link exists, current, no extrapolation errors.
2. Localisation converged (AMCL particles tight / slam pose stable);
   initial pose set.
3. Costmaps receiving sensor data; obstacle layer not marking the robot
   itself or the floor as obstacles.
4. Goal inside free space and reachable; planner server active (lifecycle).
5. Controller receiving path and publishing cmd_vel; velocity limits and
   footprint not making every trajectory invalid.
6. Behaviour tree not stuck in recovery loop (clear costmap, spin, wait).

## Bringup structure
- Lifecycle-managed servers: map, localisation, planner, controller,
  smoother, behaviour, waypoint follower, BT navigator.
- Parameter file per robot: frames, footprint, sensor topics, frequencies.
- Lifecycle bringup order and bond/heartbeat failures diagnosed from logs,
  not by restarting everything blindly.

## Costmaps
- Global costmap: static map + inflation for planning; local costmap:
  rolling window, obstacle/voxel layer from LiDAR/depth, inflation.
- Inflation radius and cost scaling tuned with footprint: too small
  scrapes walls, too large blocks doorways.
- Obstacle marking/clearing ranges matched to sensor; raytrace clearing
  so moved obstacles disappear.

## Planner, controller, smoother
- Global planner choice by environment (grid A*/Dijkstra, Smac hybrid-A*
  for Ackermann, Theta* for any-angle).
- Controller (DWB, MPPI, regulated pure pursuit) matched to kinematics;
  velocity/acceleration limits from the real base, goal tolerances sane.
- Smoother for path quality; check it does not cut corners into obstacles.

## Localisation choice
- AMCL on a known static map: particle filter, needs good initial pose,
  struggles in symmetric/featureless spaces.
- slam_toolbox: mapping and lifelong localisation, pose-graph; use when
  map must update or no prior map exists.
- Odometry quality underpins both: fuse encoders+IMU before blaming Nav2.

## Tuning method
Change one parameter group at a time, same test route, record success,
time, near-collisions. Keep a parameter diff file per experiment.
Visualise costmaps, plan and footprint in RViz/Foxglove during tests.

## Pitfalls
- Copying parameters between Nav2 releases with renamed plugins.
- Inflation radius smaller than robot radius.
- Sensor frame or timestamp errors presenting as planner failures.
- Goal tolerance tighter than localisation accuracy: robot orbits goal.
