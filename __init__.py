import os
import shutil


os.makedirs('Emotion_Detection', exist_ok=True)


with open('Emotion_Detection/__init__.py', 'w') as f:
    pass


if os.path.exists('emotion_detection.py'):
    shutil.move('emotion_detection.py', 'Emotion_Detection/emotion_detection.py')
    print("emotion_detection.py moved into Emotion_Detection directory.")
else:
    print("emotion_detection.py not found in the current directory. Please ensure it exists.")

print("Directory structure created: Emotion_Detection/__init__.py and Emotion_Detection/emotion_detection.py")
