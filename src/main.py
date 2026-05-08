from core.captureEngine import CaptureEngine
from processing.signal_processor import SignalProcessor
from visualization.visualizer import Visualizer


capture = CaptureEngine()

processor = SignalProcessor(
    rate=44100,
    chunk=1024
)

visualizer = Visualizer(
    capture,
    processor
)

capture.start()

try:

    visualizer.start()

finally:

    capture.stop()