import rclpy # ROS2のPythonクライアントライブラリをインポート
from rclpy.node import Node # ROS2のノードを作成するためのクラスをインポート
from nav_msgs.msg import Odometry # ROS2の標準メッセージ型のOdometry(オドメトリ)をインポート

# メッセージをサブスクライブするSubscribeOdomクラスの定義
class SubscribeOdom(Node): # SubscribeOdomクラスはNodeクラスを継承している

    # クラスの初期化関数の定義
    def __init__(self):
        super().__init__('subscribe_odom')  # ノードの名前をsubscribe_odomに設定

        # 'odom'という名前のトピックから、Odometry型のメッセージをサブスクライブするサブスクライバを作成
        # サブスクライバ = self.create_subscription(メッセージ型, 'トピック名', コールバック関数, キューサイズ)
        self.subscription = self.create_subscription(Odometry, '/sobit_pro/odom', self.odom_callback, 10)

    # サブスクライブしたメッセージを処理するコールバック関数の定義
    def odom_callback(self, msg):
        # ログに受信したオドメトリの位置情報を表示
        self.get_logger().info(f"受け取ったオドメトリー: {msg}")
    
# メイン関数の定義
def main(args=None):
    rclpy.init(args=args) # ROS2システムの初期化
    subscribe_odom = SubscribeOdom() # SubscribeOdomクラスのインスタンスを作成
    
    try:
        rclpy.spin(subscribe_odom) # ノードを動かして、コールバック関数を呼び出し続ける
    except KeyboardInterrupt: # Ctrl+Cで終了した場合の例外処理
        pass  # Ctrl+Cで終了した場合は何もしない
    finally:
        subscribe_odom.destroy_node() # ノードを破棄
        if rclpy.ok():  # ROS2システムがまだ動いている場合はシャットダウン
            rclpy.shutdown() # ROS2システムをシャットダウン
        print("プログラムを終了します")  # プログラム終了のメッセージを表示

# スクリプトが直接実行された場合にmain関数を呼び出す
if __name__ == '__main__':
    main() # メイン関数を呼び出す