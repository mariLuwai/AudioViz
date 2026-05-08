# engine/capture_engine.py

import pyaudio
import numpy as np
from queue import Queue


class CaptureEngine:
    def __init__(
        self,
        rate=44100,
        chunk=1024,
        channels=1
    ):
        self.rate = rate
        self.chunk = chunk
        self.channels = channels

        self.audio = pyaudio.PyAudio()

        self.queue = Queue()

        self.stream = None

    def callback(self, in_data, frame_count, time_info, status):
        """
        Callback executado automaticamente
        quando um novo chunk de áudio chega.
        """

        audio_data = np.frombuffer(
            in_data,
            dtype=np.int16
        )

        self.queue.put(audio_data)

        return (in_data, pyaudio.paContinue)

    def start(self):

        self.stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=self.channels,
            rate=self.rate,
            input=True,
            frames_per_buffer=self.chunk,
            stream_callback=self.callback
        )

        self.stream.start_stream()

    def get_audio_data(self):

        if not self.queue.empty():
            return self.queue.get()

        return None

    def stop(self):

        self.stream.stop_stream()
        self.stream.close()

        self.audio.terminate()