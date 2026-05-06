import rclpy                        # ROS2のPythonクライアントライブラリをインポート
from rclpy.node import Node         # ROS2のノードを作成するためのクラスをインポート
from geometry_msgs.msg import Twist # ROS2の標準メッセージ型のTwist(速度指令)をインポート
from nav_msgs.msg import Odometry # ROS2の標準メッセージ型のOdometry(オドメトリ)をインポート

# メッセージをパブリッシュするPublishVelクラスの定義
class PublishVel(Node): # PublishVelクラスはNodeクラスを継承している

    # クラスの初期化関数の定義
    def __init__(self):
        super().__init__('publish_vel')  # ノードの名前をpublish_velに設定

        # 'cmd_vel'という名前のトピックに、Twist型のメッセージをパブリッシュするパブリッシャを作成
        # パブリッシャー = self.create_publisher(メッセージ型, 'トピック名', パブリッシャが保持できるメッセージの最大数)
        self.publisher = self.create_publisher(Twist, '/sobit_pro/cmd_vel', 10)

        timer_period = 0.5  # タイマーの周期を0.5秒に設定
        # タイマーを作成し、timer_callback関数を呼び出す
        self.timer = self.create_timer(timer_period, self.timer_callback)   # タイマー = self.create_timer(周期, 呼び出す関数)
        self.subscription = self.create_subscription(Odometry, '/sobit_pro/odom', self.odom_callback, 10)
    
    # タイマーのコールバック関数の定義
    def timer_callback(self):

        msg = Twist() # Twist型のメッセージを作成

        # メッセージの線形速度を設定
        msg.linear.x = 0.5  # 前進速度を0.5 m/s
        msg.linear.y = 0.0  # 横方向の速度は0 m/s
        msg.linear.z = 0.0  # 上下方向の速度は0 m

        # メッセージの角速度を設定
        msg.angular.x = 0.0  # ロール方向の回転速度は0 rad/s
        msg.angular.y = 0.0  # ピッチ方向の回転速度は0 rad/s
        msg.angular.z = 0.0  # ヨー方向の回転速度は0.0 rad/s

        self.publisher.publish(msg)    # メッセージをパブリッシュ
        self.get_logger().info('"%s"というメッセージを送信中' % msg) # ログにパブリッシュしたメッセージを表示

    def odom_callback(self, msg):
        self.get_logger().info(f"受け取ったオドメトリー: {msg}")

# メイン関数の定義
def main(args=None):
    rclpy.init(args=args)   # ROS2システムの標準化
    publish_vel = PublishVel() # PublishVelクラスのインスタンスを作成
    
    try:
        rclpy.spin(publish_vel)  # ノードを動かして、コールバック関数を呼び出し続ける
    except KeyboardInterrupt: # Ctrl+Cで終了した場合の例外処理
        pass  # Ctrl+Cで終了した場合は何もしない
    finally:
        publish_vel.destroy_node()  # ノードを破棄
        if rclpy.ok():  # ROS2システムがまだ動いている場合はシャットダウン
            rclpy.shutdown()       # ROS2システムをシャットダウン
        print("プログラムを終了します")  # プログラム終了のメッセージを表示

# スクリプトが直接実行された場合にmain関数を呼び出す
if __name__ == '__main__':
    main()  # メイン関数を呼び出す
    # odometryに対応させられるのがない
    #if odometryが1.0を受け取ったときに、ロボットが停止する
    #どこにif文を書くか