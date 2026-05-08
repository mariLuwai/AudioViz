import numpy as np
import matplotlib.pyplot as plt
#import scipy.io.wavfile


FS = 100 
T = np.linspace(0,2,2*FS, endpoint=False)

def create_signal(f0, f1):
    
    return np.sin(2*np.pi*f0*T) + 0.5*np.sin(2*np.pi*f1*T) + 0.3*np.random.randn(len(T))


signal = create_signal(3,7)
fft_val = np.fft.fft(signal)
freqs = np.fft.fftfreq(len(fft_val), 1/FS)

#filter

# passa-baixa
# passa-alta
cut = 1000 # Hz

filtered = fft_val.copy()[np.abs(freqs)>cut] = 0


#features

#magnitude
# frequencia dominante





mask = freqs>0

plt.figure(figsize = (12,4))
plt.subplot(1,2,1)
plt.plot(T,signal)
plt.title("Sinal no tempo")
plt.subplot(1,2,2) 
plt.stem(freqs, np.abs(fft_val))
plt.title("Sinal na frequência")
plt.tight_layout()
plt.show()


