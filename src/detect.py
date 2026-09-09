"""
Main orchestrator for the Smart Wild Animal Detection System.
Runs inference via YOLO and triggers hardware/software alerts.
"""
import cv2
import time
from ultralytics import YOLO
from camera import Camera
from telegram_alert import TelegramNotifier
from buzzer import Buzzer

# Configuration limits to prevent notification spam
ALERT_COOLDOWN_SECONDS = 30 
TARGET_CLASSES = ['wildpig', 'monkey', 'dog']

def main():
    # 1. Initialize System Components
    print("[INFO] Loading YOLO model...")
    model = YOLO('../model/best.pt')  # Load custom trained model
    
    cam = Camera(source=0)  # Use 0 for webcam or RTSP link for CCTV
    buzzer = Buzzer(pin=18)
    
    # In a real setup, tokens should be loaded from a .env file
    notifier = TelegramNotifier(bot_token="YOUR_BOT_TOKEN", chat_id="YOUR_CHAT_ID")
    
    last_alert_time = 0
    print("[INFO] System running. Press 'q' to quit.")

    try:
        while True:
            ret, frame = cam.get_frame()
            if not ret:
                break

            # 2. Run Inference
            results = model(frame, conf=0.60) # 60% confidence threshold
            
            detected_animals = []
            
            for result in results:
                for box in result.boxes:
                    class_id = int(box.cls[0])
                    class_name = model.names[class_id]
                    
                    if class_name in TARGET_CLASSES:
                        if class_name not in detected_animals:
                            detected_animals.append(class_name)

            # Draw bounding boxes on the frame for visual output
            annotated_frame = results[0].plot()
            cv2.imshow("Wild Animal Detection Feed", annotated_frame)

            # 3. Handle Alerts & Hardware Logic
            current_time = time.time()
            if detected_animals and (current_time - last_alert_time) > ALERT_COOLDOWN_SECONDS:
                animal_list = ", ".join(detected_animals).upper()
                print(f"[ALERT] Intrusion detected: {animal_list}")

                # Trigger deterrence
                buzzer.trigger_alarm(duration=5)
                
                # Capture evidence and notify owner
                evidence_path = "temp_alert.jpg"
                cv2.imwrite(evidence_path, annotated_frame)
                notifier.send_photo(
                    image_path=evidence_path, 
                    caption=f"ALERT: {animal_list} detected on premises!"
                )
                
                last_alert_time = current_time

            # Graceful exit
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    finally:
        # 4. Clean up resources
        cam.release()
        buzzer.cleanup()
        cv2.destroyAllWindows()
        print("[INFO] System shut down securely.")

if __name__ == "__main__":
    main()
