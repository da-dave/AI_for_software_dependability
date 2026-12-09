import rospy
from std_msgs.msg import String
import time

def publisher(topic_name, message_content, rate):
    rospy.init_node('rosbag_publisher', anonymous=True)
    pub = rospy.Publisher(topic_name, String, queue_size=10)
    rate_hz = rate
    rate_timer = rospy.Rate(rate_hz)

    rospy.loginfo(f"Starting publisher on topic {topic_name} at {rate} Hz.")

    while not rospy.is_shutdown():
        # Create and publish the message
        msg = String()
        msg.data = message_content
        pub.publish(msg)
        rospy.loginfo(f"Published: {message_content}")

        # Wait for the next cycle
        rate_timer.sleep()

if __name__ == '__main__':
    # Configuration
    TOPIC = "/my_test_topic"
    MESSAGE = "Hello ROSbag!"
    PUBLISH_RATE = 1.0  # 1 Hz

    try:
        publisher(TOPIC, MESSAGE, PUBLISH_RATE)
    except rospy.ROSInterruptException:
        pass
    rospy.loginfo("Publisher stopped.")
