"""
Controls the physical hardware buzzer to wild animals.
Includes a fallback for testing on non-IoT devices.
"""
import time

try:
    import RPi.GPIO as GPIO # type: ignore
    HARDWARE_AVAILABLE = True
except ImportError:
    # Fallback for local testing on a standard PC/Mac
    HARDWARE_AVAILABLE = False

class Buzzer:
    def __init__(self, pin=18):
        """Initializes the GPIO pin for the buzzer."""
        self.pin = pin
        if HARDWARE_AVAILABLE:
            GPIO.setmode(GPIO.BCM)
            GPIO.setup(self.pin, GPIO.OUT)
            GPIO.output(self.pin, GPIO.LOW)

    def trigger_alarm(self, duration=3):
        """
        Activates the buzzer for a specified duration to deter the animal.
        """
        if HARDWARE_AVAILABLE:
            GPIO.output(self.pin, GPIO.HIGH)
            time.sleep(duration)
            GPIO.output(self.pin, GPIO.LOW)
        else:
            print(f"[MOCK HARDWARE] Buzzer sounding for {duration} seconds!")

    def cleanup(self):
        """Cleans up hardware pins on exit."""
        if HARDWARE_AVAILABLE:
            GPIO.cleanup()