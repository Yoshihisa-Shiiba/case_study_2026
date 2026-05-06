import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

class PublishVel(Node):

    def __init__(self):
        super().__init__('publish_vel')

        # パブリッシャとサブスクライバの設定
        self.publisher = self.create_publisher(Twist, '/sobit_pro/cmd_vel', 10)
        self.subscription = self.create_subscription(Odometry, '/sobit_pro/odom', self.odom_callback, 10)

        # 制御用の変数
        self.timer_period = 0.1  # 0.5秒だと反応が遅れることがあるので少し速めに設定
        self.timer = self.create_timer(self.timer_period, self.timer_callback)
        
        self.current_x = 0.0     # 現在のx座標を保存する変数
        self.is_goal = False     # 1m到達したかどうかのフラグ

    def odom_callback(self, msg):
        # オドメトリから現在のx座標を取得
        self.current_x = msg.pose.pose.position.x
        self.get_logger().info(f"現在の走行距離: {self.current_x:.2f} m")

        # もし1.0mを超えていたらフラグをTrueにする
        if self.current_x >= 1.0:
            if not self.is_goal:
                self.get_logger().info("--- 1.0mに到達しました。停止します ---")
            self.is_goal = True

    def timer_callback(self):
        msg = Twist()

        if self.is_goal:
            # 1m到達後はすべての速度を0にする
            msg.linear.x = 0.0
        else:
            # 1m未満なら前進
            msg.linear.x = 0.2 

        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    publish_vel = PublishVel()
    
    try:
        rclpy.spin(publish_vel)
    except KeyboardInterrupt:
        pass
    finally:
        # 終了時にロボットが動きっぱなしにならないよう、念のため停止信号を送る
        stop_msg = Twist()
        publish_vel.publisher.publish(stop_msg)
        
        publish_vel.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
        print("プログラムを終了します")

if __name__ == '__main__':
    main()