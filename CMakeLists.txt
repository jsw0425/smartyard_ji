cmake_minimum_required(VERSION 3.8)
project(smartyard_ji)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)
find_package(rclpy REQUIRED)
find_package(rosidl_default_generators REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/BlockStatus.msg"
  "srv/CraneCommand.srv"
  "action/MoveBlock.action"
)

install(PROGRAMS
  smartyard_ji/block_sensor_pub.py
  smartyard_ji/yard_monitor_sub.py
  smartyard_ji/crane_service_server.py
  smartyard_ji/block_mover_action_server.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
