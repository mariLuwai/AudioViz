# visualization/visualizer.py

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


class Visualizer:

    def __init__(self, capture, processor):

        self.capture = capture
        self.processor = processor

        self.fig, self.ax = plt.subplots()

        self.line, = self.ax.plot([], [])

        self.ax.set_xscale("log")

        self.ax.set_xlim(20, 20000)

        self.ax.set_ylim(-120, 0)

        self.ax.set_xlabel("Frequência (Hz)")
        self.ax.set_ylabel("Magnitude (dB)")

        self.ax.set_title("Spectrum Analyzer")

    def update(self, frame):

        data = self.capture.get_audio_data()

        if data is not None:

            freqs, mags = self.processor.process(data)

            self.line.set_data(freqs, mags)

        return self.line,

    def start(self):

        self.animation = FuncAnimation(
            self.fig,
            self.update,
            interval=10,
            blit=True
        )

        plt.show()