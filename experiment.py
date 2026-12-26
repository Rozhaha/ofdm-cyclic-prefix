"""Measure OFDM reconstruction error with perfect channel knowledge."""
import numpy as np


def sweep(seed=42, blocks=256, n=64):
    rng = np.random.default_rng(seed)
    bits = rng.choice([-1, 1], size=(blocks, n, 2))
    symbols = (bits[..., 0] + 1j * bits[..., 1]) / np.sqrt(2)
    tx = np.fft.ifft(symbols, axis=1, norm="ortho")
    h = np.array([1, 0, .35j, 0, 0, -.25])
    response = np.fft.fft(h, n)
    errors = []
    for cp in range(11):
        # Serialize first so channel memory extends across block boundaries.
        frame = np.concatenate([tx[:, n-cp:], tx], axis=1)
        stream = np.convolve(frame.ravel(), h)[:frame.size]
        rx = stream.reshape(frame.shape)[:, cp:]
        estimate = np.fft.fft(rx, axis=1, norm="ortho") / response
        # Discard the first block to exclude the initial channel transient.
        errors.append(np.sqrt(np.mean(abs(estimate[1:] - symbols[1:])**2)))
    return np.array(errors)


if __name__ == "__main__":
    import matplotlib.pyplot as plt
    err = sweep()
    for cp, value in enumerate(err):
        print(f"{cp:2d} samples   RMS error {value:.3e}")
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    ax.axvspan(5, 10, color="#e1f4ef")
    ax.semilogy(range(len(err)), err, "o-", color="#116966", lw=2)
    ax.set(xlabel="Cyclic prefix (samples)", ylabel="RMS symbol error",
           xticks=range(11), xlim=(-.2, 10.2))
    ax.set_title("OFDM recovery in a channel with a five-sample echo", loc="left")
    ax.text(5.3, .003, "Prefix covers the channel memory", color="#116966")
    ax.grid(axis="y", alpha=.2)
    fig.savefig("prefix.png", dpi=160)
