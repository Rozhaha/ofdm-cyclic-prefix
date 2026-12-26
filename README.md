# How long should an OFDM cyclic prefix be?

A 64-tone QPSK link has three paths at delays of 0, 2 and 5 samples. Can a one-tap frequency-domain equalizer recover the transmitted symbols?

![RMS equalization error versus prefix length](prefix.png)

The last echo arrives five samples late. A prefix of five samples lets the receiver discard the overlap from the previous symbol. For the retained samples, the channel then acts like circular convolution, so dividing each FFT bin by its known channel response recovers the transmitted symbol up to numerical precision.

## Reproduce

Run from this directory in a Python 3.10+ virtual environment.

```bash
python -m pip install -r requirements.txt
python experiment.py
python -m unittest -v
```

The script generates 256 consecutive blocks with seed 42, prints RMS error and rebuilds the figure. The test checks the transition at five samples for three seeds. The taps are 1, 0.35j and −0.25. The first block is excluded to avoid startup effects.

This is an illustrative baseband simulation with perfect timing, no noise and a fixed known channel. A longer prefix costs airtime and cannot correct Doppler or channel estimation errors.

This educational example was developed with AI assistance.
