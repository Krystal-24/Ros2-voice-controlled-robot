import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import speech_recognition as sr


class VoiceControl(Node):
    def __init__(self):
        super().__init__('voice_control')

        # Publisher to cmd_vel
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        # Speech recognizer
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        self.get_logger().info("Voice Control Node Started")

        # Start listening loop
        self.listen_voice()

    def listen_voice(self):
        while rclpy.ok():
            with self.microphone as source:
                self.get_logger().info("Say a command...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)

                try:
                    audio = self.recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=5
                    )
                    command = self.recognizer.recognize_google(audio).lower()
                    self.get_logger().info(f"Command recognized: {command}")
                    self.move_robot(command)

                except sr.WaitTimeoutError:
                    self.get_logger().warn("Listening timed out")

                except sr.UnknownValueError:
                    self.get_logger().warn("Could not understand audio")

                except sr.RequestError as e:
                    self.get_logger().error(f"Speech service error: {e}")

    def move_robot(self, command):
        msg = Twist()

        if "forward" in command:
            msg.linear.x = 0.2

        elif "backward" in command:
            msg.linear.x = -0.2

        elif "left" in command:
            msg.angular.z = 0.5

        elif "right" in command:
            msg.angular.z = -0.5

        elif "stop" in command:
            msg.linear.x = 0.0
            msg.angular.z = 0.0

        else:
            self.get_logger().info("Unknown command")
            return

        self.cmd_pub.publish(msg)
        self.get_logger().info("Velocity command published")


def main():
    rclpy.init()
    node = VoiceControl()
    rclpy.spin(node)
    rclpy.shutdown()

