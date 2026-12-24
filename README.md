# tb3_gezgin_py

ROS 2 Humble için TurtleBot3 haritada 5 noktaya otonom gezinme paketi.

## Harita Çıkarma ve Kaydetme
- `ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py`
- `ros2 run nav2_map_server map_saver_cli -f ~/map`

## Derleme ve Çalıştırma
- `colcon build --symlink-install`
- `source install/setup.bash`
- `ros2 run tb3_gezgin_py gezgin_node --ros-args --params-file config/waypoints.yaml`
