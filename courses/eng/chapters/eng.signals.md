@chapter eng.signals
@title Signals, conversion and communication
@level a2
@paper Eduqas Electronics Component 1 (sections 4, 6, 7) and Component 2 (sections 4, 5) · H404 section 6.4 · First-year degree
@time 9–11 hours
@summary A microphone, a sensor or a radio aerial gives a signal. You will describe it by its frequencies, turn it into numbers without losing what matters, turn the numbers back, and send them along a wire, a fibre or through the air, using decibels to keep count.

:::why
Your phone turns your voice into numbers, sends them by radio and turns them back into sound, many thousands of times a second. The same steps run in a heart monitor, a car's engine computer and a space probe. Get one step wrong and the numbers describe something that never happened.
:::

## Before you start

You need waves and frequency from [Waves](#phys.waves), logarithms from [Logarithms and exponentials](#math.p3.logs), binary numbers from [Number systems and binary arithmetic](#cs.data), and the op-amp circuits of [Op-amps and filters](#eng.opamps): the comparator, the summing amplifier, the Schmitt trigger, decibels and RC filters.

:::try Warm-up
Q: (#phys.waves) A radio station broadcasts at 100 MHz. Find the wavelength, taking the speed of the waves as \(3.00 \times 10^8\,\mathrm{m\,s^{-1}}\).
A: \(\lambda = c/f = 3.00 \times 10^8 / 1.00 \times 10^8 = 3.0\,\mathrm{m}\).
Q: (#cs.data) Write the binary number 1011 in denary.
A: \(8 + 0 + 2 + 1 = 11\).
Q: (#eng.opamps) An amplifier has a voltage gain of 100. What is this in decibels?
A: \(20\log_{10}100 = 40\,\mathrm{dB}\).
:::

## Analogue and digital signals

A **signal** is a quantity that changes in a way that carries information: a voltage in a wire, the brightness of light in a fibre, the field of a radio wave.

:::def Analogue signal
A signal that varies continuously and can take any value within its range, so that its shape is a copy (an analogue) of the quantity it represents.
:::

:::def Digital signal
A signal that takes only a limited set of values, usually two (logic 0 and logic 1), and changes between them at set times.
:::

A microphone gives an analogue voltage: twice the air pressure swing gives twice the voltage swing. A computer file holds the same sound as a list of numbers, each sent as a pattern of 0s and 1s.

Why go digital? Every cable, amplifier and aerial adds **noise**, small random voltages that have nothing to do with the message. An analogue receiver cannot tell noise from signal, and amplifying makes both bigger. A digital receiver only has to decide whether each pulse was a 0 or a 1. If the noise is smaller than the gap between the two levels, the decision is right, and the pulse can be rebuilt perfectly, for instance by a [Schmitt trigger](#eng.opamps). This is called **regeneration**.

:::cols
:::col Analogue
- Simple to produce from a sensor and to feed a loudspeaker.
- Infinitely fine steps in principle.
- Noise adds at every stage and cannot be removed afterwards.
- Hard to store and process exactly.
:::
:::col Digital
- Can be regenerated, checked for errors, stored, copied and encrypted.
- One channel can carry many signals in turn.
- Needs conversion at both ends.
- Rounding to numbers loses detail, and fast, accurate converters cost money.
- Usually needs a wider band of frequencies.
:::
:::

## Describing a signal: waveform and spectrum

The first description of a signal is its **waveform**, the graph of its value against time, which you see on an oscilloscope. For a repeating signal you read off the **period** \(T\), the **frequency** \(f = 1/T\) and the **amplitude**, the greatest distance from the middle value.

There is a second description, and engineers often find it more useful. Any repeating waveform can be built by adding sine waves. The frequency of the repeats is the **fundamental** \(f\). The other sine waves have frequencies that are whole multiples of it: \(2f\), \(3f\) and so on. These are the **harmonics**.

:::def Spectrum
A description of a signal by the frequencies of the sine waves that make it up and the amplitude of each, usually drawn as a graph of amplitude against frequency.
:::

A pure sine wave has a spectrum of one line. A square wave, which jumps between \(+V\) and \(-V\), is made of the fundamental and the **odd** harmonics only.

:::formula Square wave as a sum of sines
\[v(t) = \frac{4V}{\pi}\left(\sin\omega t + \frac{\sin 3\omega t}{3} + \frac{\sin 5\omega t}{5} + \dots\right)\]
\(V\) is the height of the square wave, \(\omega = 2\pi f\) and \(f\) is its frequency. The \(n\)th harmonic (\(n\) odd) has amplitude \(4V/(\pi n)\). This result is from Fourier analysis, which first-year courses teach.
:::

| Sine wave | Frequency | Amplitude for \(V = 1\) |
|---|---|---|
| fundamental | \(f\) | 1.27 |
| third harmonic | \(3f\) | 0.42 |
| fifth harmonic | \(5f\) | 0.25 |
| seventh harmonic | \(7f\) | 0.18 |

:::html
<figure class="fig small"><svg viewBox="0 0 340 324" role="img" aria-label="Three panels, each showing two periods of a square wave of height 1, dashed, with a solid approximation. Top: the fundamental sine alone, amplitude 1.27. Middle: fundamental plus third harmonic. Bottom: fundamental, third and fifth harmonics, which already looks roughly square."><path class="ax" d="M20 58L330 58"/><path class="ln-m thin dash" d="M24 58 24 30 99 30 99 86 174 86 174 30 249 30 249 86 324 86 324 58"/><path class="c1 sw2" d="M24 58C36 39 49 22 62 22 74 22 86 39 99 58 112 77 124 94 136 94 149 94 162 77 174 58 186 39 199 22 212 22 224 22 236 39 249 58 262 77 274 94 286 94 299 94 312 77 324 58"/><text class="tl" x="24" y="16">f only</text><path class="ax" d="M20 164L330 164"/><path class="ln-m thin dash" d="M24 164 24 136 99 136 99 192 174 192 174 136 249 136 249 192 324 192 324 164"/><path class="c1 sw2" d="M24 164C30 147 35 133 41 131 46 129 52 136 57 139 63 142 68 137 74 133 80 129 85 130 91 142 96 153 102 175 107 186 113 198 118 199 124 195 130 191 135 186 141 189 146 192 152 199 157 197 163 195 168 181 174 164 180 147 185 133 191 131 196 129 202 136 207 139 213 142 218 137 224 133 230 129 235 130 241 142 246 153 252 175 257 186 263 198 268 199 274 195 280 191 285 186 291 189 296 192 302 199 307 197 313 195 318 181 324 164"/><text class="tl" x="24" y="122">f + 3f</text><path class="ax" d="M20 270L330 270"/><path class="ln-m thin dash" d="M24 270 24 242 99 242 99 298 174 298 174 242 249 242 249 298 324 298 324 270"/><path class="c1 sw2" d="M24 270C27 255 31 242 34 238 37 234 41 240 44 243 47 246 51 246 54 243 57 241 61 238 64 240 67 241 71 245 74 245 77 245 81 240 84 238 87 235 91 238 94 249 97 261 101 279 104 291 107 302 111 305 114 302 117 300 121 295 124 295 127 295 131 299 134 300 137 302 141 299 144 297 147 294 151 294 154 297 157 300 161 306 164 302 167 298 171 285 174 270 177 255 181 242 184 238 187 234 191 240 194 243 197 246 201 246 204 243 207 241 211 238 214 240 217 241 221 245 224 245 227 245 231 240 234 238 237 235 241 238 244 249 247 261 251 279 254 291 257 302 261 305 264 302 267 300 271 295 274 295 277 295 281 299 284 300 287 302 291 299 294 297 297 294 301 294 304 297 307 300 311 306 314 302 317 298 321 285 324 270"/><text class="tl" x="24" y="228">f + 3f + 5f</text><text class="ts" x="328" y="317" text-anchor="end">time</text></svg><figcaption>A square wave (dashed) built from sine waves. Each panel adds the next odd harmonic, and the sum gets squarer. The amplitudes are 4/π, then a third and a fifth of that.</figcaption></figure>
:::

The sharp edges come from the high harmonics. Lose them in a cable or a filter and the corners become rounded. So every channel has a **bandwidth**, and a signal that needs more than the channel passes comes out changed.

:::def Bandwidth
The range of frequencies that a signal contains, or that a system passes: the highest frequency minus the lowest. Unit: Hz.
:::

:::eg A 2.0 kHz square wave switches between +5.0 V and −5.0 V. List the sine waves in it up to 10 kHz with their amplitudes, and state the bandwidth a link needs to pass them.
The square wave has only the fundamental and odd harmonics: 2.0, 6.0 and 10 kHz. [B1]

**Fundamental:** \(\dfrac{4 \times 5.0}{\pi} = 6.37\,\mathrm{V}\) [M1] [A1]

**Third and fifth:** \(6.37/3 = 2.12\,\mathrm{V}\) and \(6.37/5 = 1.27\,\mathrm{V}\) [A1]

The link must pass everything up to 10 kHz, so its bandwidth must be at least 10 kHz. [B1]

**Check.** The fundamental is bigger than the square wave itself. That is right: the other harmonics subtract from it in the middle of each half cycle and flatten the top.
:::

A spectrum can be read back into a waveform, and it tells an engineer things the waveform hides.

:::eg The spectrum of a vibration signal from a gearbox has lines of 2.0 V at 50 Hz, 0.60 V at 150 Hz and 0.90 V at 420 Hz. State the period of the slowest part, the bandwidth a recorder needs, and which line is not a harmonic of the shaft's 50 Hz.
**Period:** \(T = 1/50 = 20\,\mathrm{ms}\) [B1]

**Bandwidth:** the recorder must pass frequencies up to 420 Hz. [B1]

**Harmonics of 50 Hz** are 100, 150, 200 Hz and so on. 150 Hz is the third harmonic, but 420 Hz is not a multiple of 50. [M1] [A1]

**Decision.** The shaft turning explains 50 and 150 Hz. The 420 Hz line has another cause, such as gear teeth meshing, and its growth over weeks would be worth watching. [B1]
:::

Speech and music are not repeating waveforms for long. Their spectra are bands: a telephone carries roughly 300 Hz to 3.4 kHz, and a good music system up to about 20 kHz, near the limit of young ears. To see a spectrum on a bench, an instrument or a computer calculates it from samples, using the **Fourier transform**.

## Sampling

A converter cannot read a voltage continuously. It reads it at regular instants.

:::def Sampling
Measuring the value of a signal at regularly spaced instants. The number of samples per second is the **sampling frequency** \(f_s\), in hertz.
:::

How often is often enough? Between samples the signal is unknown. If it could wiggle up and down between two samples, the samples would not show it.

:::key The sampling theorem
To keep all the information in a signal, sample it at a frequency **at least twice** the highest frequency it contains:
\[f_s \ge 2f_{\max}\]
(Exactly twice is the limit and can fail, so real systems sample faster.) The frequency \(f_s/2\) is the **Nyquist frequency**: the highest frequency a sampler can represent.
:::

:::eg A telephone system passes speech up to 3.4 kHz. Find the lowest sampling rate, and explain the choice of 8 kHz.
**Lowest rate:** \(f_s \ge 2 \times 3.4 = 6.8\,\mathrm{kHz}\) [M1] [A1]

**Why 8 kHz.** A real filter cannot cut off sharply at 3.4 kHz. Sampling at 8 kHz makes the Nyquist frequency 4.0 kHz, leaving 600 Hz between the wanted band and 4 kHz for the filter to fall. [B1]
:::

### Aliasing

Sample too slowly and you do not merely lose detail. You get a **different signal**.

:::def Aliasing
The appearance, after sampling, of a frequency that was not in the original signal, caused by sampling a frequency above the Nyquist frequency.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 190" role="img" aria-label="A 7 hertz cosine, solid, and a 3 hertz cosine, dashed, over one second. Eleven dots every 0.1 seconds lie on both curves at once."><path class="ax" d="M20 108L334 108"/><path class="c1 sw2" d="M24 56C27.6 56 31.1 80.8 34.7 108C38.3 135.2 41.9 160 45.4 160C49 160 52.6 135.2 56.1 108C59.7 80.8 63.3 56 66.9 56C70.4 56 74 80.8 77.6 108C81.1 135.2 84.7 160 88.3 160C91.9 160 95.4 135.2 99 108C102.6 80.8 106.1 56 109.7 56C113.3 56 116.9 80.8 120.4 108C124 135.2 127.6 160 131.1 160C134.7 160 138.3 135.2 141.9 108C145.4 80.8 149 56 152.6 56C156.1 56 159.7 80.8 163.3 108C166.9 135.2 170.4 160 174 160C177.6 160 181.1 135.2 184.7 108C188.3 80.8 191.9 56 195.4 56C199 56 202.6 80.8 206.1 108C209.7 135.2 213.3 160 216.9 160C220.4 160 224 135.2 227.6 108C231.1 80.8 234.7 56 238.3 56C241.9 56 245.4 80.8 249 108C252.6 135.2 256.1 160 259.7 160C263.3 160 266.9 135.2 270.4 108C274 80.8 277.6 56 281.1 56C284.7 56 288.3 80.8 291.9 108C295.4 135.2 299 160 302.6 160C306.1 160 309.7 135.2 313.3 108C316.9 80.8 320.4 56 324 56"/><path class="c2 sw2 dash" d="M24 56C30.2 56 36.5 69.2 42.8 88.1C49 107 55.2 130.3 61.5 144.8C67.8 159.2 74 163.9 80.2 156C86.5 148.2 92.8 128.4 99 108C105.2 87.6 111.5 67.8 117.8 60C124 52.1 130.2 56.8 136.5 71.2C142.8 85.7 149 109 155.2 127.9C161.5 146.8 167.8 160 174 160C180.2 160 186.5 146.8 192.8 127.9C199 109 205.2 85.7 211.5 71.2C217.8 56.8 224 52.1 230.2 60C236.5 67.8 242.8 87.6 249 108C255.2 128.4 261.5 148.2 267.8 156C274 163.9 280.2 159.2 286.5 144.8C292.8 130.3 299 107 305.2 88.1C311.5 69.2 317.8 56 324 56"/><circle class="fi" cx="24" cy="56" r="3.6"/><circle class="fi" cx="54" cy="124.1" r="3.6"/><circle class="fi" cx="84" cy="150.1" r="3.6"/><circle class="fi" cx="114" cy="65.9" r="3.6"/><circle class="fi" cx="144" cy="91.9" r="3.6"/><circle class="fi" cx="174" cy="160" r="3.6"/><circle class="fi" cx="204" cy="91.9" r="3.6"/><circle class="fi" cx="234" cy="65.9" r="3.6"/><circle class="fi" cx="264" cy="150.1" r="3.6"/><circle class="fi" cx="294" cy="124.1" r="3.6"/><circle class="fi" cx="324" cy="56" r="3.6"/><path class="c1 sw2" d="M18 18L44 18"/><text class="tl" x="50" y="22">7 Hz</text><path class="c2 sw2 dash" d="M104 18L130 18"/><text class="tl" x="136" y="22">3 Hz</text><circle class="fi" cx="196" cy="18" r="3.6"/><text class="tl" x="206" y="22">samples at 10 Hz</text><text class="ts" x="24" y="180" text-anchor="middle">0 s</text><text class="ts" x="174" y="180" text-anchor="middle">0.5 s</text><text class="ts" x="324" y="180" text-anchor="middle">1 s</text></svg><figcaption>Sampling at 10 Hz, a 7 Hz wave and a 3 Hz wave give exactly the same samples. Nothing after the sampler can tell them apart.</figcaption></figure>
:::

A 7 Hz signal sampled at 10 Hz is above the Nyquist frequency of 5 Hz. Its samples are those of a 3 Hz wave, so the converter, and everything after it, sees 3 Hz.

:::proof Why the alias is at \(f_s - f\)
Take a wave \(\cos 2\pi f t\), sampled at \(t = n/f_s\) for whole numbers \(n\). The samples are \(\cos(2\pi f n/f_s)\).

Now take a wave of frequency \(f_s - f\). Its samples are \(\cos\!\left(2\pi (f_s - f) n/f_s\right) = \cos(2\pi n - 2\pi f n/f_s)\).

A cosine repeats every \(2\pi\), and \(2\pi n\) is a whole number of turns, so this is \(\cos(-2\pi fn/f_s)\).

A cosine is the same for an angle and its negative, so this is \(\cos(2\pi fn/f_s)\): the same samples.

The same argument with any whole number \(k\) shows that \(f\), \(f - kf_s\) and \(kf_s - f\) all give the same samples.
:::

:::formula Alias frequency
\[f_{\text{alias}} = \lvert f - kf_s\rvert\]
where \(k\) is the whole number that brings the answer between 0 and \(f_s/2\). For a frequency between \(f_s/2\) and \(f_s\), this is \(f_s - f\).
:::

Once sampled, an alias cannot be removed, because it looks exactly like a real signal. So the high frequencies must be removed **before** sampling.

:::def Anti-aliasing filter
An analogue low-pass filter placed before an analogue-to-digital converter to remove frequencies above half the sampling frequency.
:::

:::eg A music recorder samples at 44.1 kHz. An ultrasonic cleaner in the next room produces 25 kHz, which no one can hear. What happens if it reaches the converter without a filter?
\(25\,\mathrm{kHz}\) is above the Nyquist frequency of 22.05 kHz, so it aliases. [B1]

\[f_{\text{alias}} = 44.1 - 25 = 19.1\,\mathrm{kHz}\] [M1] [A1]

**Decision.** The recording gains a 19.1 kHz tone that was never heard in the room. The recorder needs a low-pass filter that passes up to 20 kHz and blocks what would fold back into the audio band. [B1]
:::

:::eg A heart monitor needs the parts of the signal up to 40 Hz and samples at 80 Hz. Mains wiring adds 50 Hz hum. A designer suggests an RC low-pass filter with \(R = 39\,\mathrm{k\Omega}\) and \(C = 100\,\mathrm{nF}\) before the converter. Is this enough? Suggest a better design.
**Where the hum goes:** 50 Hz is above the Nyquist frequency of 40 Hz, so it appears at \(80 - 50 = 30\,\mathrm{Hz}\), inside the heart signal. [M1] [A1]

**The filter's break frequency** (from [Op-amps and filters](#eng.opamps)):
\[f_b = \frac{1}{2\pi RC} = \frac{1}{2\pi \times 39\,000 \times 100 \times 10^{-9}} = 40.8\,\mathrm{Hz}\] [M1] [A1]

**Its effect on 50 Hz:** the output is \(1/\sqrt{1 + (50/40.8)^2} = 0.63\) of the input. [A1] It removes barely a third of the hum, because a single RC filter cuts off very gently.

**Decision.** Sample faster, at 250 Hz, so the Nyquist frequency is 125 Hz. The hum then stays at 50 Hz, apart from the wanted band below 40 Hz, and software removes it with a sharp digital filter. [B1] The RC filter stays, to stop much higher frequencies.
:::

The widget below lets you sample a signal and see what comes back. The dashed line is the smooth wave that passes through the samples; the steps are the samples after they have been rounded to numbers. It opens on 7 Hz sampled at 10 Hz. Raise \(f_s\) until the dashed wave follows the signal. Then reduce the number of bits, and finally choose the square wave, whose harmonics can alias even when its fundamental does not.

:::html
<div class="widget" data-w="eng-sampling" data-f="7" data-fs="10" data-bits="3" data-wave="sine"></div>
:::

You should have found that the alias disappears once \(f_s\) is more than twice 7 Hz, that fewer bits give coarser steps without changing the frequency, and that a square wave needs a much higher sampling rate than its fundamental suggests.

### Holding the sample still

A conversion takes time. If the input moves during that time, the number you get belongs to no single instant. So a **sample-and-hold** circuit, a fast electronic switch and a capacitor, comes first: the switch closes for a moment so the capacitor follows the input, then opens, and the capacitor holds that voltage while the converter works.

:::eg An 8-bit converter covers the whole swing of a 1.0 kHz sine wave. Without a sample-and-hold, how short must the conversion be if the input is not to change by more than one step during it?
**The fastest change** of \(A\sin 2\pi ft\) is \(2\pi fA\), at the zero crossings. [M1]

**One step** is the range \(2A\) divided by 256. [B1]

**Time:** \(2\pi fA\,t \le \dfrac{2A}{256}\), so \(t \le \dfrac{1}{256\pi f} = \dfrac{1}{256 \times \pi \times 1000} = 1.24\,\mathrm{\mu s}\) [M1] [A1]

**Decision.** A simple converter that counts up to the answer (the digital-ramp converter, below) with a 1 MHz clock would take up to 255 µs, far too long. Add a sample-and-hold, and only the switch has to be fast. [B1]
:::

## Quantisation and resolution

Each sample is turned into a whole number with a fixed number of bits.

:::def Quantisation
Rounding each sample to one of a limited number of levels, so that it can be written as a binary number.
:::

With \(n\) bits there are \(2^n\) different codes: 256 for 8 bits, 65 536 for 16.

:::formula Resolution
\[\text{resolution} = \frac{\text{input range}}{2^n}\]
The resolution is the change in input that makes the output change by one, the size of one **step** (also called one LSB, the value of the least significant bit).
:::

The difference between the true sample and the value its code stands for is the **quantisation error**. If the converter rounds to the nearest level, the error is at most half a step. Some converters instead give the number of whole steps below the input, and then the error is anything up to one step. Over many samples the error behaves like added random noise, called **quantisation noise**. More bits make smaller steps and less noise.

:::eg A 10-bit converter has an input range of 0 to 5.00 V and gives the number of whole steps below the input. Find its resolution, its output for 3.300 V and the error.
**Resolution:** \(5.00/2^{10} = 5.00/1024 = 4.88\,\mathrm{mV}\) [M1] [A1]

**Steps in 3.300 V:** \(3.300/0.004883 = 675.8\), so the output is 675, which is 1010100011 in binary. [M1] [A1]

**Value represented:** \(675 \times 4.883 = 3296\,\mathrm{mV}\), an error of about 4 mV, less than one step. [A1]

**Check.** 3.3 V is about two thirds of 5 V, and 675 is about two thirds of 1024.
:::

:::eg A greenhouse logger must record temperatures from −20 to 80 °C in steps of 0.1 °C or finer. Its sensor circuit turns that range into 0 to 3.3 V. Choose the number of bits.
**Steps needed:** \(100 / 0.1 = 1000\). [M1]

\(2^9 = 512\) is too few; \(2^{10} = 1024\) is enough. So \(n = 10\). [A1]

**Resolution then:** \(100/1024 = 0.098\,^\circ\mathrm{C}\), which is \(3.3/1024 = 3.22\,\mathrm{mV}\). [M1] [A1]

**Decision.** 10 bits just meets the requirement. A 12-bit converter costs little more, gives steps of 0.024 °C and leaves room for noise, so choose 12 bits if the budget allows. Remember that fine steps do not make the sensor accurate. [B1]
:::

How big is quantisation noise compared with the signal? For a sine wave that fills the input range there is a neat answer, in decibels.

:::proof The signal-to-noise ratio of an ideal converter
Let one step be \(q\) and the converter have \(n\) bits, so the range is \(2^nq\).

A full-scale sine wave has amplitude \(2^nq/2\), so its rms value is \(\dfrac{2^n q}{2\sqrt2}\).

Rounding to the nearest level leaves an error \(e\) between \(-q/2\) and \(+q/2\), with every value equally likely.

Its mean square is \(\dfrac1q\displaystyle\int_{-q/2}^{q/2} e^2\,\mathrm de = \dfrac{q^2}{12}\), so its rms value is \(\dfrac{q}{\sqrt{12}}\).

The ratio of the rms values is \(\dfrac{2^n q}{2\sqrt2} \times \dfrac{\sqrt{12}}{q} = 2^n\sqrt{1.5}\).

In decibels, \(20\log_{10}(2^n\sqrt{1.5}) = 6.02n + 1.76\).
:::

:::key Every bit is worth about 6 dB
\[\text{SNR} \approx 6.02n + 1.76\ \mathrm{dB}\]
for a full-scale sine wave and an ideal converter. An 8-bit converter reaches about 50 dB, a 16-bit one about 98 dB.
:::

## Data rate

:::def Data rate (bit rate)
The number of bits sent or produced each second. Unit: bit per second (bit/s).
:::

:::formula Data rate from sampling
\[\text{data rate} = f_s \times n \times \text{number of channels}\]
Divide by 8 to get bytes per second. A byte is 8 bits: kbit/s and kB/s differ by a factor of 8.
:::

:::eg Stereo audio is sampled at 44.1 kHz with 16 bits per channel. Find the data rate and the storage for 3.0 minutes of music.
**Rate:** \(44\,100 \times 16 \times 2 = 1\,411\,200\,\mathrm{bit/s} = 1.41\,\mathrm{Mbit/s}\) [M1] [A1]

**Bits in 180 s:** \(1.4112 \times 10^6 \times 180 = 2.54 \times 10^8\) [M1]

**Bytes:** \(2.54 \times 10^8 / 8 = 3.18 \times 10^7\), about 31.8 MB. [A1]

**Check.** About 10 MB a minute is the size of an uncompressed audio file. Compression, described in [Images, sound and compression](#cs.media), makes it many times smaller.
:::

## Digital to analogue: the summing-amplifier DAC

A **digital-to-analogue converter** (DAC) turns a binary number back into a voltage. The simplest uses the summing amplifier of [Op-amps and filters](#eng.opamps). Each bit drives one input resistor, and each resistor is twice the one before, so each bit counts for half as much as the one above it.

:::html
<figure class="fig small"><svg viewBox="0 0 300 218" role="img" aria-label="Four digital inputs b3, b2, b1 and b0 feed resistors R, 2R, 4R and 8R, which all join the minus input of an op-amp. A feedback resistor R F connects the output to the minus input. The plus input is at 0 volts."><path class="f1 s-ink sw1" d="M180 140L230 164 180 188Z"/><text class="tl" x="189" y="156" text-anchor="middle">−</text><text class="tl" x="189" y="180" text-anchor="middle">+</text><circle class="fp s-ink sw1" cx="32" cy="44" r="3"/><text class="tl" x="24" y="48" text-anchor="end">b<tspan class="ts" dy="3">3</tspan></text><path class="ln" d="M35 44L64 44"/><rect class="f2 s-ink sw1" x="64" y="38" width="32" height="12"/><path class="ln" d="M96 44L128 44"/><text class="tl" x="80" y="32" text-anchor="middle">R</text><circle class="fp s-ink sw1" cx="32" cy="80" r="3"/><text class="tl" x="24" y="84" text-anchor="end">b<tspan class="ts" dy="3">2</tspan></text><path class="ln" d="M35 80L64 80"/><rect class="f2 s-ink sw1" x="64" y="74" width="32" height="12"/><path class="ln" d="M96 80L128 80"/><text class="tl" x="80" y="68" text-anchor="middle">2R</text><circle class="fp s-ink sw1" cx="32" cy="116" r="3"/><text class="tl" x="24" y="120" text-anchor="end">b<tspan class="ts" dy="3">1</tspan></text><path class="ln" d="M35 116L64 116"/><rect class="f2 s-ink sw1" x="64" y="110" width="32" height="12"/><path class="ln" d="M96 116L128 116"/><text class="tl" x="80" y="104" text-anchor="middle">4R</text><circle class="fp s-ink sw1" cx="32" cy="152" r="3"/><text class="tl" x="24" y="156" text-anchor="end">b<tspan class="ts" dy="3">0</tspan></text><path class="ln" d="M35 152L64 152"/><rect class="f2 s-ink sw1" x="64" y="146" width="32" height="12"/><path class="ln" d="M96 152L128 152"/><text class="tl" x="80" y="140" text-anchor="middle">8R</text><path class="ln" d="M128 44L128 152"/><path class="ln" d="M128 152L180 152"/><circle class="fi" cx="128" cy="80" r="2.8"/><circle class="fi" cx="128" cy="116" r="2.8"/><circle class="fi" cx="128" cy="152" r="2.8"/><circle class="fi" cx="156" cy="152" r="2.8"/><path class="ln" d="M156 152L156 92 180 92"/><rect class="f2 s-ink sw1" x="180" y="86" width="32" height="12"/><path class="ln" d="M212 92L250 92 250 164"/><text class="tl" x="196" y="80" text-anchor="middle">R<tspan class="ts" dy="3">F</tspan></text><circle class="fi" cx="250" cy="164" r="2.8"/><path class="ln" d="M230 164L275 164"/><circle class="fp s-ink sw1" cx="278" cy="164" r="3"/><text class="tl" x="276" y="152" text-anchor="middle">V<tspan class="ts" dy="3">out</tspan></text><path class="ln" d="M180 176L166 176 166 190"/><path class="ln" d="M166 190L166 197"/><path class="ln" d="M157 197L175 197"/><path class="ln" d="M160.5 201L171.5 201"/><path class="ln" d="M164 205L168 205"/></svg><figcaption>A 4-bit digital-to-analogue converter: a summing amplifier whose input resistors double from one bit to the next.</figcaption></figure>
:::

The − input is a virtual earth, so each input that is at logic 1 (voltage \(V_1\)) sends a current \(V_1/R_{\text{bit}}\) through \(R_F\), and the currents add.

:::formula Weighted-resistor DAC
\[V_{out} = -V_1R_F\left(\frac{b_3}{R} + \frac{b_2}{2R} + \frac{b_1}{4R} + \frac{b_0}{8R}\right)\]
Each \(b\) is 0 or 1, \(b_3\) is the most significant bit and \(V_1\) is the voltage of a logic 1.
:::

:::eg A 4-bit DAC has \(R = 10\,\mathrm{k\Omega}\) (so 20, 40 and 80 kΩ follow), \(R_F = 5.1\,\mathrm{k\Omega}\) and logic 1 at 5.0 V. Find the output for 1011, the size of one step and the output for 1111.
**For 1011:** \(b_3 = b_1 = b_0 = 1\) and \(b_2 = 0\):
\[V_{out} = -5.0 \times 5.1 \times \left(\frac{1}{10} + \frac{1}{40} + \frac{1}{80}\right) = -3.51\,\mathrm{V}\] [M1] [A1]

(The kilohms cancel.)

**One step** is the effect of \(b_0\) alone: \(5.0 \times 5.1/80 = 0.319\,\mathrm{V}\). [M1] [A1]

**Full scale** (1111) is 15 steps: \(-4.78\,\mathrm{V}\). [A1]

**Check.** 1011 is 11 in denary, and \(11 \times 0.319 = 3.51\,\mathrm{V}\). The minus sign can be removed by a second inverting amplifier of gain −1.
:::

The weighted-resistor DAC is simple but needs very accurate resistors once there are many bits. In an 8-bit converter the top bit is worth 128 steps, so a 1% error in its resistor shifts the output by 1.28 steps, and increasing the number by one, from 01111111 to 10000000, can make the voltage go **down**. Chips avoid this with a resistor ladder that uses only two values (the R–2R ladder), which can be made matched.

A DAC fed with a stream of numbers gives a staircase, holding each value until the next one arrives. Its steps contain frequencies around \(f_s\) and above that were never in the original. A second low-pass filter, the **reconstruction filter**, removes them and leaves the smooth wave.

:::warn Five classic slips
- "Sample at twice the frequency" means twice the **highest** frequency in the signal, not twice the frequency you care most about.
- **Bits and bytes:** data rates are usually in bits per second; memory in bytes. Divide by 8.
- **\(2^n\) or \(2^n - 1\):** this course takes resolution as range \(\div 2^n\), as Eduqas does. A flash converter has \(2^n - 1\) comparators.
- Decibels **add** along a chain; never multiply them together.
- Use \(10\log_{10}\) for power ratios and \(20\log_{10}\) for voltage ratios.
:::

## Analogue to digital: flash and digital-ramp ADCs

### The flash converter

The fastest way to find which level a voltage is at is to compare it with every level at once.

:::html
<figure class="fig small"><svg viewBox="0 0 340 262" role="img" aria-label="A flash converter. Four equal resistors in a chain between V ref and 0 volts give taps at three quarters, one half and one quarter of V ref. Each tap goes to the minus input of a comparator; the input voltage goes to all three plus inputs. The comparator outputs C3, C2 and C1 feed an encoder whose outputs are the two bits B1 and B0."><circle class="fp s-ink sw1" cx="72" cy="16" r="3"/><text class="tl" x="80" y="20">V<tspan class="ts" dy="3">ref</tspan></text><path class="ln" d="M72 19L72 34"/><rect class="f2 s-ink sw1" x="66" y="34" width="12" height="32"/><rect class="f2 s-ink sw1" x="66" y="86" width="12" height="32"/><rect class="f2 s-ink sw1" x="66" y="138" width="12" height="32"/><rect class="f2 s-ink sw1" x="66" y="190" width="12" height="32"/><path class="ln" d="M72 66L72 86"/><path class="ln" d="M72 118L72 138"/><path class="ln" d="M72 170L72 190"/><path class="ln" d="M72 222L72 236"/><path class="ln" d="M72 236L72 243"/><path class="ln" d="M63 243L81 243"/><path class="ln" d="M66.5 247L77.5 247"/><path class="ln" d="M70 251L74 251"/><path class="f1 s-ink sw1" d="M170 40L220 64 170 88Z"/><text class="tl" x="179" y="56" text-anchor="middle">+</text><text class="tl" x="179" y="80" text-anchor="middle">−</text><circle class="fi" cx="72" cy="76" r="2.8"/><path class="ln" d="M72 76L170 76"/><text class="tl" x="60" y="80" text-anchor="end">¾ V<tspan class="ts" dy="3">ref</tspan></text><path class="ln" d="M124 52L170 52"/><path class="ln" d="M220 64L250 64"/><text class="tl" x="235" y="57" text-anchor="middle">C3</text><path class="f1 s-ink sw1" d="M170 92L220 116 170 140Z"/><text class="tl" x="179" y="108" text-anchor="middle">+</text><text class="tl" x="179" y="132" text-anchor="middle">−</text><circle class="fi" cx="72" cy="128" r="2.8"/><path class="ln" d="M72 128L170 128"/><text class="tl" x="60" y="132" text-anchor="end">½ V<tspan class="ts" dy="3">ref</tspan></text><path class="ln" d="M124 104L170 104"/><path class="ln" d="M220 116L250 116"/><text class="tl" x="235" y="109" text-anchor="middle">C2</text><path class="f1 s-ink sw1" d="M170 144L220 168 170 192Z"/><text class="tl" x="179" y="160" text-anchor="middle">+</text><text class="tl" x="179" y="184" text-anchor="middle">−</text><circle class="fi" cx="72" cy="180" r="2.8"/><path class="ln" d="M72 180L170 180"/><text class="tl" x="60" y="184" text-anchor="end">¼ V<tspan class="ts" dy="3">ref</tspan></text><path class="ln" d="M124 156L170 156"/><path class="ln" d="M220 168L250 168"/><text class="tl" x="235" y="161" text-anchor="middle">C1</text><path class="ln" d="M124 52L124 242"/><circle class="fi" cx="124" cy="104" r="2.8"/><circle class="fi" cx="124" cy="156" r="2.8"/><circle class="fp s-ink sw1" cx="124" cy="245" r="3"/><text class="tl" x="134" y="250">V<tspan class="ts" dy="3">in</tspan></text><rect class="f2 s-ink sw1" x="250" y="40" width="46" height="150"/><text class="ts" x="273" y="112" text-anchor="middle">encoder</text><path class="ln" d="M296 90L312 90"/><text class="tl" x="316" y="94">B1</text><path class="ln" d="M296 140L312 140"/><text class="tl" x="316" y="144">B0</text></svg><figcaption>A 2-bit flash converter. A chain of equal resistors makes three reference voltages; each comparator switches high when the input is above its own one.</figcaption></figure>
:::

A chain of equal resistors is a potential divider with many taps. Each comparator checks the input against one tap. All the comparators below the input go high and all those above stay low, like the mercury in a thermometer. A **priority encoder**, a set of logic gates, turns that pattern into binary. Its output is the number of the **highest** input that is 1, whatever the lower ones do: with C2 and C1 both high it gives 2, which is 10.

| Input | C3 | C2 | C1 | B1 B0 |
|---|---|---|---|---|
| below \(\tfrac14V_{\text{ref}}\) | 0 | 0 | 0 | 00 |
| \(\tfrac14\) to \(\tfrac12V_{\text{ref}}\) | 0 | 0 | 1 | 01 |
| \(\tfrac12\) to \(\tfrac34V_{\text{ref}}\) | 0 | 1 | 1 | 10 |
| above \(\tfrac34V_{\text{ref}}\) | 1 | 1 | 1 | 11 |

An \(n\)-bit flash converter needs \(2^n\) resistors and \(2^n - 1\) comparators.

:::eg A 3-bit flash converter has \(V_{\text{ref}} = 8.0\,\mathrm{V}\). Find its comparator thresholds, its output for 5.3 V, and the number of comparators in an 8-bit and a 12-bit version.
Eight equal resistors give thresholds at 1.0, 2.0, 3.0, 4.0, 5.0, 6.0 and 7.0 V. [B1]

5.3 V is above the first five, so five comparators are high, and the output is 101. [M1] [A1]

8 bits: \(2^8 - 1 = 255\). 12 bits: \(2^{12} - 1 = 4095\). [B1]

**Check.** Each extra bit doubles the number of comparators, so flash converters are used where speed matters more than resolution.
:::

### The digital-ramp converter

The second method uses one comparator and a DAC, and trades speed for simplicity.

:::html
<figure class="fig small"><svg viewBox="0 0 330 250" role="img" aria-label="Block diagram. A clock feeds a gate, the gate feeds a counter, the counter's binary number goes to the output and to a DAC. The DAC voltage and the input voltage feed a comparator, whose output closes the gate when the DAC voltage passes the input."><rect class="f2 s-ink sw1" x="14" y="20" width="70" height="34"/><text class="tl" x="49" y="41.5" text-anchor="middle">clock</text><rect class="f2 s-ink sw1" x="118" y="20" width="70" height="34"/><text class="tl" x="153" y="41.5" text-anchor="middle">gate</text><rect class="f2 s-ink sw1" x="222" y="20" width="80" height="34"/><text class="tl" x="262" y="41.5" text-anchor="middle">counter</text><path class="ln" d="M84 37L118 37" marker-end="url(#ahs)"/><path class="ln" d="M188 37L222 37" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="222" y="112" width="80" height="34"/><text class="tl" x="262" y="133.5" text-anchor="middle">DAC</text><path class="ln" d="M262 54L262 112" marker-end="url(#ahs)"/><path class="ln" d="M262 80L320 80"/><circle class="fi" cx="262" cy="80" r="2.8"/><path class="ln" d="M318 80L326 80" marker-end="url(#ahs)"/><text class="ts" x="326" y="72" text-anchor="end">out</text><rect class="f2 s-ink sw1" x="118" y="192" width="110" height="34"/><text class="tl" x="173" y="213.5" text-anchor="middle">comparator</text><path class="ln" d="M262 146L262 209"/><path class="ln" d="M262 209L228 209" marker-end="url(#ahs)"/><circle class="fp s-ink sw1" cx="30" cy="209" r="3"/><text class="tl" x="30" y="196" text-anchor="middle">V<tspan class="ts" dy="3">in</tspan></text><path class="ln" d="M33 209L118 209" marker-end="url(#ahs)"/><path class="ln" d="M153 192L153 130"/><path class="ln" d="M153 130L153 54" marker-end="url(#ahs)"/><text class="ts" x="161" y="120">stop when</text><text class="ts" x="161" y="134">DAC &gt; V<tspan class="ts" dy="3">in</tspan></text><text class="ts" x="232" y="232">DAC voltage</text></svg><figcaption>A digital-ramp converter. The counter counts up until the DAC's voltage passes the input; then the comparator closes the gate and the count is the answer.</figcaption></figure>
:::

:::steps
1. Reset the counter to zero. The DAC output is zero.
2. The gate lets clock pulses into the counter, so the count rises by one each pulse and the DAC voltage climbs like a staircase.
3. When the staircase passes the input, the comparator switches and closes the gate.
4. The count is the digital value. Reset, and start the next conversion.
:::

The time depends on the input: up to \(2^n\) clock pulses. The input must also stay still during the count, so a **sample-and-hold** circuit (a switch and a capacitor) captures it first. A faster relative, the successive-approximation converter, tries one bit at a time and needs only \(n\) steps.

:::eg An 8-bit digital-ramp converter has steps of 20 mV and a 1.0 MHz clock. Find the output and conversion time for 3.21 V, and the highest signal frequency it can digitise if the worst-case time sets the sampling rate.
**Count:** the DAC passes 3.21 V when \(20k > 3210\), so at \(k = 161\) (3.22 V). [M1] [A1]

**Time:** 161 pulses of 1.0 µs: 161 µs. [A1]

**Worst case:** 255 pulses, 255 µs, so at most \(1/255\,\mathrm{\mu s} = 3920\) conversions a second. [M1] [A1]

**Highest frequency:** half of 3920, about 1.96 kHz. [A1]

**Check.** The same converter with a flash design would take well under a microsecond, but would need 255 comparators instead of one.
:::

:::eg Choose a converter type for (a) a bench thermometer that shows a reading twice a second to 12 bits, and (b) a radio receiver that samples at 20 MHz with 6 bits.
(a) At 1 MHz, a 12-bit ramp conversion takes at most 4.1 ms, far less than the 500 ms available. **Ramp** (or successive approximation): one comparator, cheap. [M1] [A1]

(b) A sample arrives every 50 ns, so a ramp converter would need a 1.3 GHz clock. **Flash**: 63 comparators, all working at once. [M1] [A1]

**Decision.** Speed first: if the time per sample allows many steps, use the cheaper method.
:::

## Communication systems

:::html
<figure class="fig small"><svg viewBox="0 0 300 270" role="img" aria-label="A chain from top to bottom: information source and input transducer, transmitter, channel, receiver, output transducer. Noise enters the channel from the side."><rect class="f2 s-ink sw1" x="40" y="10" width="150" height="38"/><text class="tl" x="115" y="26" text-anchor="middle">input transducer</text><text class="tl" x="115" y="41" text-anchor="middle">(microphone)</text><path class="ln" d="M115 48L115 62" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="40" y="62" width="150" height="38"/><text class="tl" x="115" y="78" text-anchor="middle">transmitter</text><text class="tl" x="115" y="93" text-anchor="middle">(code, modulate)</text><path class="ln" d="M115 100L115 114" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="40" y="114" width="150" height="38"/><text class="tl" x="115" y="130" text-anchor="middle">channel</text><text class="tl" x="115" y="145" text-anchor="middle">(cable, fibre, air)</text><path class="ln" d="M115 152L115 166" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="40" y="166" width="150" height="38"/><text class="tl" x="115" y="182" text-anchor="middle">receiver</text><text class="tl" x="115" y="197" text-anchor="middle">(recover, amplify)</text><path class="ln" d="M115 204L115 218" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="40" y="218" width="150" height="38"/><text class="tl" x="115" y="234" text-anchor="middle">output transducer</text><text class="tl" x="115" y="249" text-anchor="middle">(loudspeaker)</text><path class="c2 sw2" d="M260 133L192 133" marker-end="url(#ahs)"/><text class="tl" x="232" y="124" text-anchor="middle">noise</text></svg><figcaption>The parts of any communication system, from a phone call to a space probe. Noise gets in on the way.</figcaption></figure>
:::

Each block has a job. A **transducer** changes energy from one form to another, such as sound to voltage. The **transmitter** puts the signal into a form that the channel can carry. The **channel** is what lies between: copper wire, optical fibre or space. The **receiver** recovers the signal.

:::def Channel
The path along which a signal travels, or the band of frequencies given to one signal.
:::

Two limits govern how much a channel carries. The bandwidth sets how fast the signal may change, and noise sets how many different levels can be told apart.

:::formula Channels and data rate
\[N_{\text{channels}} = \frac{\text{available bandwidth}}{\text{channel bandwidth}} \qquad \text{maximum data rate} = 2 \times \text{bandwidth}\]
The second rule gives the greatest rate, in bit/s, for a two-level signal in a channel of that bandwidth in hertz.
:::

:::eg A radio system has 200 kHz of spectrum, divided into channels of 12.5 kHz. Find the number of channels, the greatest data rate in each and the total.
**Channels:** \(200/12.5 = 16\) [M1] [A1]

**Each:** \(2 \times 12.5 = 25\,\mathrm{kbit/s}\) [M1] [A1]

**Total:** \(16 \times 25 = 400\,\mathrm{kbit/s}\), which is twice the whole bandwidth, as it must be. [B1]

**Check.** 16 channels of 12.5 kHz fill 200 kHz exactly; a real system would leave guard bands (unused gaps of frequency between neighbouring channels) and fit fewer.
:::

### Gain, attenuation and noise in decibels

A signal weakens along a channel. The loss is called **attenuation**, and it is quoted in decibels: a cable or fibre loses a certain number of dB for every kilometre.

:::def Attenuation
The reduction in the power of a signal as it travels, usually given in decibels, or in decibels per kilometre for a cable or fibre.
:::

Recall that a power gain is \(G = 10\log_{10}(P_{out}/P_{in})\), in decibels. A loss is a negative gain. Because logarithms turn multiplication into addition, you **add** the gains and losses of the stages in turn.

:::eg A transmitter sends 1.0 mW into 12 km of fibre that loses 0.35 dB per km, through two connectors of 0.50 dB each and four splices (permanent joins between two lengths of fibre) of 0.10 dB each. The receiver needs 0.40 mW, and the designer wants 3.0 dB to spare. Amplifiers of 3, 6 or 10 dB are available. Choose one.
**Total loss:** \(12 \times 0.35 + 2 \times 0.50 + 4 \times 0.10 = 5.6\,\mathrm{dB}\) [M1] [A1]

**Without an amplifier** the power arriving is \(1.0 \times 10^{-5.6/10} = 0.28\,\mathrm{mW}\): too little. [B1]

**Required level:** 0.40 mW is \(10\log_{10}0.40 = -3.98\,\mathrm{dB}\) relative to 1 mW. With 3.0 dB to spare, the signal must arrive at \(-0.98\,\mathrm{dB}\). [M1]

**Gain needed:** \(G - 5.6 \ge -0.98\), so \(G \ge 4.6\,\mathrm{dB}\) [A1]

**Decision.** Choose 6 dB. The signal arrives at \(+0.4\,\mathrm{dB}\), or 1.10 mW, with 4.4 dB to spare. The 3 dB amplifier would leave only 1.4 dB. [B1]
:::

:::def Signal-to-noise ratio (SNR)
The ratio of the signal power to the noise power, \(10\log_{10}(P_S/P_N)\), or for voltages across the same resistance \(20\log_{10}(V_S/V_N)\). Unit: dB.
:::

:::eg A sensor sends 1.2 V rms down a long cable. Interference adds 3.0 mV rms of noise at the receiving end. Find the SNR at the sending end with that noise, and at the receiving end if the cable loses 20 dB of signal.
**With the full signal:** \(20\log_{10}(1.2/0.0030) = 20\log_{10}400 = 52.0\,\mathrm{dB}\) [M1] [A1]

**After 20 dB of loss** the signal is a tenth, 0.12 V, and the noise is unchanged: \(20\log_{10}40 = 32.0\,\mathrm{dB}\) [M1] [A1]

**Decision.** Every decibel of loss comes straight off the SNR. Amplify at the **sensor** end, before the noise is added, rather than at the receiver, where the amplifier raises noise and signal together. [B1]
:::

### Repeaters: amplify or regenerate?

A long link needs **repeaters** along the way. An analogue repeater is an amplifier: it makes up the loss of its section, but it amplifies the noise it receives and adds some of its own.

:::eg An analogue cable link has 10 identical sections, each followed by an amplifier that exactly makes up the loss. The first section alone gives an SNR of 50 dB. Find the SNR at the far end, assuming every section adds the same noise power.
The signal leaves each amplifier at the same level, so only the noise builds up. [B1]

Ten equal noise powers add to **ten times** the noise of one section. [M1]

**SNR:** \(50 - 10\log_{10}10 = 40\,\mathrm{dB}\) [M1] [A1]

**Compare.** A digital link rebuilds the pulses at each repeater, so noise from one section is not passed to the next. The far end sees only the noise of the last section, provided no single section is noisy enough to turn a 0 into a 1. [B1]
:::

## Modulation: AM and FM

A voice has frequencies of a few kilohertz. A radio wave of that frequency would need an enormous aerial, and every station would sit on the same frequencies. So the message is carried on a much higher frequency.

:::def Modulation
Changing a property of a high-frequency wave, the **carrier**, in step with a lower-frequency message signal.
:::

:::def Amplitude modulation (AM)
Modulation in which the amplitude of the carrier varies in step with the message.
:::

:::def Frequency modulation (FM)
Modulation in which the frequency of the carrier varies in step with the message, while its amplitude stays constant.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 282" role="img" aria-label="Three traces against time over one and a half periods of the message. The message is a slow cosine. The AM wave is a fast carrier whose envelope, dashed, follows the message, tall where the message is high and short where it is low. The FM wave has a constant height, with cycles crowded together where the message is high and spread out where it is low."><path class="ax" d="M16 46L332 46"/><text class="tl" x="16" y="12">message</text><path class="ax" d="M16 136L332 136"/><text class="tl" x="16" y="92">AM</text><path class="ax" d="M16 232L332 232"/><text class="tl" x="16" y="196">FM</text><path class="c2 sw2" d="M20 26C37 26 54 36 72 46 89 56 106 66 123 66 140 66 157 56 174 46 192 36 209 26 226 26 243 26 260 36 278 46 295 56 312 66 329 66"/><path class="ln-m thin dash" d="M20 102C37 102 54 108 72 115 89 122 106 128 123 128 140 128 157 122 174 115 192 108 209 102 226 102 243 102 260 108 278 115 295 122 312 128 329 128"/><path class="ln-m thin dash" d="M20 170C37 170 54 164 72 157 89 150 106 144 123 144 140 144 157 150 174 157 192 164 209 170 226 170 243 170 260 164 278 157 295 150 312 144 329 144"/><path class="c1" d="M20 102C22 102 25 133 27 153 29 173 31 172 34 152 36 132 38 104 41 105 43 105 45 133 47 151 50 168 52 167 54 150 57 133 59 110 61 111 63 112 66 134 68 147 70 160 73 158 75 146 77 134 80 118 82 119 84 120 86 135 89 143 91 152 93 150 96 142 98 134 100 125 102 125 105 126 107 135 109 141 112 146 114 146 116 140 118 135 121 128 123 128 125 128 128 135 130 140 132 146 134 146 137 141 139 135 141 126 144 125 146 125 148 134 150 142 153 150 155 152 157 143 160 135 162 120 164 119 166 118 169 134 171 146 173 158 176 160 178 147 180 134 183 112 185 111 187 110 189 133 192 150 194 167 196 168 199 151 201 133 203 105 205 105 208 104 210 132 212 152 215 172 217 173 219 153 221 133 224 102 226 102 228 102 231 133 233 153 235 173 237 172 240 152 242 132 244 104 247 105 249 105 251 133 253 151 256 168 258 167 260 150 263 133 265 110 267 111 269 112 272 134 274 147 276 160 279 158 281 146 283 134 286 118 288 119 290 120 292 135 295 143 297 152 299 150 302 142 304 134 306 125 308 125 311 126 313 135 315 141 318 146 320 146 322 140 324 135 327 128 329 128"/><path class="c1" d="M20 204C22 204 24 239 26 253 28 268 30 250 31 228 33 206 35 198 37 216 39 234 41 262 43 260 45 257 47 226 49 212 51 198 52 207 54 226 56 246 58 264 60 259 62 254 64 230 66 216 68 202 70 201 72 214 73 226 75 247 77 255 79 264 81 259 83 248 85 236 87 220 89 211 91 202 92 202 94 209 96 216 98 230 100 240 102 251 104 259 106 260 108 261 110 255 112 247 113 238 115 227 117 218 119 210 121 204 123 204 125 204 127 210 129 218 131 227 133 238 134 247 136 255 138 261 140 260 142 259 144 251 146 240 148 230 150 216 152 209 154 202 155 202 157 211 159 220 161 236 163 248 165 259 167 264 169 255 171 247 173 226 174 214 176 201 178 202 180 216 182 230 184 254 186 259 188 264 190 246 192 226 194 207 195 198 197 212 199 226 201 257 203 260 205 262 207 234 209 216 211 198 213 206 215 228 216 250 218 268 220 253 222 239 224 204 226 204 228 204 230 239 232 253 234 268 236 250 237 228 239 206 241 198 243 216 245 234 247 262 249 260 251 257 253 226 255 212 257 198 258 207 260 226 262 246 264 264 266 259 268 254 270 230 272 216 274 202 276 201 277 214 279 226 281 247 283 255 285 264 287 259 289 248 291 236 293 220 295 211 297 202 298 202 300 209 302 216 304 230 306 240 308 251 310 259 312 260 314 261 316 255 318 247 319 238 321 227 323 218 325 210 327 204 329 204"/><text class="ts" x="330" y="276" text-anchor="end">time</text></svg><figcaption>The same message (top) sent by amplitude modulation and by frequency modulation. In AM the height of the carrier follows the message; in FM its frequency does.</figcaption></figure>
:::

### Depth of modulation and AM bandwidth

The outline of an AM wave, its **envelope**, follows the message. From the greatest and least heights of the envelope you find how strongly the carrier is modulated.

:::formula Depth of modulation
\[m = \frac{V_{\max} - V_{\min}}{V_{\max} + V_{\min}} \times 100\%\]
\(V_{\max}\) and \(V_{\min}\) are the greatest and least amplitudes of the envelope, both measured from the centre line of the trace.
:::

If the message is too strong (\(m\) above 100%), the envelope would have to go below zero. It folds over instead, and the receiver hears distortion.

:::proof Why an AM wave needs a bandwidth of twice the message frequency
A carrier of amplitude \(V_c\) modulated by one tone is \(v = V_c(1 + m\cos\omega_i t)\cos\omega_c t\), with \(m\) written as a fraction.

Multiply out: \(v = V_c\cos\omega_c t + mV_c\cos\omega_i t\cos\omega_c t\).

Use \(\cos A\cos B = \tfrac12[\cos(A - B) + \cos(A + B)]\):
\[v = V_c\cos\omega_c t + \frac{mV_c}{2}\cos(\omega_c - \omega_i)t + \frac{mV_c}{2}\cos(\omega_c + \omega_i)t\]

So the wave is three sine waves: the carrier at \(f_c\) and two **side frequencies** at \(f_c - f_i\) and \(f_c + f_i\).

They span from \(f_c - f_i\) to \(f_c + f_i\), a width of \(2f_i\).
:::

:::key AM bandwidth
\[\text{bandwidth} = 2f_i\]
where \(f_i\) is the highest message frequency. A real message holds many frequencies, so each side frequency becomes a whole band of them, a **side band**. The two side bands carry the message; the carrier itself carries none.
:::

:::eg An oscilloscope shows an AM signal whose envelope swings between 6.0 V and 2.0 V (peak values). The carrier is at 810 kHz and the message is a 4.5 kHz tone. Find the depth of modulation, the side frequencies and their amplitude, and the bandwidth.
\[m = \frac{6.0 - 2.0}{6.0 + 2.0} \times 100 = 50\%\] [M1] [A1]

**Side frequencies:** \(810 \mp 4.5\), that is 805.5 and 814.5 kHz. [B1]

**Carrier amplitude** is the middle of the envelope, \(V_c = 4.0\,\mathrm{V}\), so each side frequency has amplitude \(mV_c/2 = 0.50 \times 4.0/2 = 1.0\,\mathrm{V}\). [M1] [A1]

**Bandwidth:** \(2 \times 4.5 = 9.0\,\mathrm{kHz}\) [A1]

**Check.** The carrier and two side frequencies rebuild the peak: \(4.0 + 1.0 + 1.0 = 6.0\,\mathrm{V}\).
:::

### FM bandwidth

In FM the carrier frequency moves above and below its resting value. The greatest shift is the **frequency deviation** \(\Delta f_c\). The ratio of this to the message frequency is the **modulation index**.

:::formula FM modulation index and bandwidth
\[\beta = \frac{\Delta f_c}{f_i} \qquad \text{bandwidth} = 2(\Delta f_c + f_i) = 2(1 + \beta)f_i\]
\(\Delta f_c\) is the greatest frequency deviation and \(f_i\) the message frequency. This is **Carson's rule**, an approximation for the range that holds nearly all the power.
:::

:::eg An FM broadcast transmitter has a peak deviation of 75 kHz. Find \(\beta\) and the bandwidth for a message tone of 15 kHz, and for one of 1.0 kHz.
**15 kHz:** \(\beta = 75/15 = 5.0\), bandwidth \(= 2(75 + 15) = 180\,\mathrm{kHz}\) [M1] [A1] [A1]

**1.0 kHz:** \(\beta = 75\), bandwidth \(= 2(75 + 1) = 152\,\mathrm{kHz}\) [A1]

**Check.** The bandwidth is set mainly by the deviation, not by the message. AM with the same 15 kHz audio would need only \(2 \times 15 = 30\,\mathrm{kHz}\), one sixth as much. That is why broadcast FM is used at VHF, around 100 MHz, where there is room.
:::

:::cols
:::col AM
- Simple, cheap transmitters and receivers.
- Narrow bandwidth, so many stations fit.
- Noise adds to the amplitude, so it is heard directly.
:::
:::col FM
- Much better sound in noise: the receiver clips off amplitude changes, since the message is in the frequency.
- Wide bandwidth.
- More complex circuits.
:::
:::

In the radio wave, \(c = f\lambda\) still holds. The widget from [Waves](#phys.waves) shows a travelling wave. Change its frequency and wavelength and watch the speed of the crests. A radio wave is the same picture at \(3.00 \times 10^8\,\mathrm{m\,s^{-1}}\).

:::html
<div class="widget" data-w="phys-wave" data-mode="progressive"></div>
:::

## Sharing a channel: FDM and TDM

One cable or fibre is expensive, so many signals share it.

:::def Multiplexing
Sending several signals along one channel so that they can be separated at the other end.
:::

:::def Frequency-division multiplexing (FDM)
Each signal is moved, by modulating a different carrier, to its own band of frequencies. All signals travel at the same time.
:::

:::def Time-division multiplexing (TDM)
Each signal uses the whole channel for a short time slot, in turn. A set of one slot for every signal is a **frame**, and the frames repeat at the sampling rate of each signal.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 214" role="img" aria-label="Top: frequency division multiplexing. Three blocks, channel 1, 2 and 3, side by side along the frequency axis with gaps called guard bands between them. Bottom: time division multiplexing. Along the time axis the slots repeat in the order 1, 2, 3, 1, 2, 3; one set of three slots is a frame."><text class="tl" x="16" y="16">FDM</text><rect class="f1 s-ink sw1" x="40" y="30" width="78" height="40"/><text class="tl" x="79" y="54.5" text-anchor="middle">channel 1</text><rect class="f1 s-ink sw1" x="132" y="30" width="78" height="40"/><text class="tl" x="171" y="54.5" text-anchor="middle">channel 2</text><rect class="f1 s-ink sw1" x="224" y="30" width="78" height="40"/><text class="tl" x="263" y="54.5" text-anchor="middle">channel 3</text><path class="ax" d="M24 70L316 70"/><text class="ts" x="316" y="88" text-anchor="end">frequency</text><text class="ts" x="125" y="88" text-anchor="middle">guard band</text><path class="ln-m thin" d="M125 77L125 72"/><text class="tl" x="16" y="118">TDM</text><rect class="f1 s-ink sw1" x="28" y="130" width="45" height="36"/><text class="tl" x="50.5" y="153" text-anchor="middle">1</text><rect class="f2 s-ink sw1" x="75" y="130" width="45" height="36"/><text class="tl" x="97.5" y="153" text-anchor="middle">2</text><rect class="f2 s-ink sw1" x="122" y="130" width="45" height="36"/><text class="tl" x="144.5" y="153" text-anchor="middle">3</text><rect class="f1 s-ink sw1" x="169" y="130" width="45" height="36"/><text class="tl" x="191.5" y="153" text-anchor="middle">1</text><rect class="f2 s-ink sw1" x="216" y="130" width="45" height="36"/><text class="tl" x="238.5" y="153" text-anchor="middle">2</text><rect class="f2 s-ink sw1" x="263" y="130" width="45" height="36"/><text class="tl" x="285.5" y="153" text-anchor="middle">3</text><path class="ax" d="M24 166L318 166"/><text class="ts" x="316" y="184" text-anchor="end">time</text><path class="ln thin" d="M28 192L167 192"/><path class="ln thin" d="M28 187L28 197"/><path class="ln thin" d="M167 187L167 197"/><text class="ts" x="98" y="209" text-anchor="middle">one frame</text></svg><figcaption>Two ways to share one channel. FDM gives each signal its own band of frequencies all the time; TDM gives each the whole band for a short time, in turn.</figcaption></figure>
:::

FDM is how radio stations share the air: your receiver's tuner is a band-pass filter that picks out one. A small **guard band** between channels gives the filters room. TDM suits digital signals, since a bit can be squeezed into a short time.

:::eg Eight speech signals, each 4.0 kHz wide, are sent by FDM with 1.0 kHz guard bands between neighbours. Find the total bandwidth.
There are 8 channels and 7 gaps between them. [M1]

\[8 \times 4.0 + 7 \times 1.0 = 39\,\mathrm{kHz}\] [A1]

**Check.** More than the 32 kHz of the speech alone, by the 7 kHz of gaps.
:::

:::eg A telephone exchange sends 30 voice channels by TDM, each sampled at 8.0 kHz with 8 bits per sample. Find the bit rate, the length of a frame, the length of one channel's slot and of one bit.
**Bit rate:** \(30 \times 8000 \times 8 = 1.92 \times 10^6\,\mathrm{bit/s}\) [M1] [A1]

**Frame:** one sample from each channel, repeated 8000 times a second, so \(1/8000 = 125\,\mathrm{\mu s}\) [B1]

**Slot:** \(125/30 = 4.17\,\mathrm{\mu s}\) [A1]

**Bit:** \(125/240 = 0.521\,\mathrm{\mu s}\) [A1]

**Check.** \(1/0.521\,\mathrm{\mu s} = 1.92\,\mathrm{Mbit/s}\). Real European trunk lines, called E1, use 32 slots, two of them for synchronisation and signalling, giving 2.048 Mbit/s.
:::

## Pulse modulation: PAM, PWM and PPM

A carrier does not have to be a sine wave. It can be a steady train of pulses. Each pulse carries one sample of the message, so the pulse rate obeys the sampling theorem. A pulse has three things you can change: how tall it is, how wide it is and when it arrives.

:::def Pulse amplitude modulation (PAM)
Pulses at a fixed rate and width whose **height** follows the message.
:::

:::def Pulse width modulation (PWM)
Pulses at a fixed rate and height whose **width** follows the message.
:::

:::def Pulse position modulation (PPM)
Identical pulses, each delayed from the start of its time slot by an amount that follows the message.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 320" role="img" aria-label="Four traces over eight equal time slots. Top: a sine wave message, sampled at the start of each slot. PAM: a narrow pulse at the start of each slot whose height equals the sample. PWM: pulses of equal height starting at each slot, wide for a large sample and narrow for a small one. PPM: identical narrow pulses, each delayed from the start of its slot by an amount that grows with the sample."><path class="ln-m thin dash" d="M40 20L40 312"/><path class="ln-m thin dash" d="M76 20L76 312"/><path class="ln-m thin dash" d="M112 20L112 312"/><path class="ln-m thin dash" d="M148 20L148 312"/><path class="ln-m thin dash" d="M184 20L184 312"/><path class="ln-m thin dash" d="M220 20L220 312"/><path class="ln-m thin dash" d="M256 20L256 312"/><path class="ln-m thin dash" d="M292 20L292 312"/><path class="ln-m thin dash" d="M328 20L328 312"/><path class="ax" d="M32 74L334 74"/><text class="tl halo" x="32" y="18">message</text><path class="ax" d="M32 152L334 152"/><text class="tl halo" x="32" y="96">PAM</text><path class="ax" d="M32 230L334 230"/><text class="tl halo" x="32" y="174">PWM</text><path class="ax" d="M32 308L334 308"/><text class="tl halo" x="32" y="252">PPM</text><path class="c1 sw2" d="M40 50C48 47 56 43 64 40 72 37 80 35 88 33 96 32 104 31 112 31 120 31 128 32 136 33 144 35 152 37 160 40 168 43 176 47 184 50 192 53 200 57 208 60 216 63 224 65 232 67 240 68 248 69 256 69 264 69 272 68 280 67 288 65 296 63 304 60 312 57 320 53 328 50"/><circle class="fi" cx="40" cy="50" r="2.8"/><circle class="fi" cx="76" cy="36.4" r="2.8"/><circle class="fi" cx="112" cy="30.8" r="2.8"/><circle class="fi" cx="148" cy="36.4" r="2.8"/><circle class="fi" cx="184" cy="50" r="2.8"/><circle class="fi" cx="220" cy="63.6" r="2.8"/><circle class="fi" cx="256" cy="69.2" r="2.8"/><circle class="fi" cx="292" cy="63.6" r="2.8"/><path class="c1 sw2" d="M32 152H40V128h7V152H76V114.4h7V152H112V108.8h7V152H148V114.4h7V152H184V128h7V152H220V141.6h7V152H256V147.2h7V152H292V141.6h7V152H334"/><path class="c1 sw2" d="M32 230H40V190h17V230H76V190h24.4V230H112V190h27.4V230H148V190h24.4V230H184V190h17V230H220V190h9.6V230H256V190h6.6V230H292V190h9.6V230H334"/><path class="c1 sw2" d="M32 308H55V268h5V308H98.4V268h5V308H137.4V268h5V308H170.4V268h5V308H199V268h5V308H227.6V268h5V308H260.6V268h5V308H299.6V268h5V308H334"/></svg><figcaption>One message sent three ways. PAM changes the height of each pulse, PWM its width and PPM its delay from the start of the slot.</figcaption></figure>
:::

To name a waveform, ask what changes. Heights differ: PAM. Widths differ: PWM. Every pulse is identical but the gaps between them differ: PPM. You meet PWM again as the way to control a motor's speed, in [Transformers, motors and generators](#eng.motors). PAM is also what the sampling stage of a PCM transmitter produces, before the samples are turned into numbers.

**Noise.** Noise adds a small random voltage to the signal. In PAM the height **is** the message, so the noise goes straight into it and cannot be taken out. In PWM and PPM the message is in the **timing** of the edges. The receiver can restore clean pulses with a Schmitt trigger, which throws away the noise on the tops and bottoms. Noise matters only where it moves the moment an edge crosses the threshold, and for a steep edge that is very little. The price is that steep edges need a wide bandwidth.

:::eg A sensor voltage of 0 to 4.0 V is sent 8000 times a second by pulses of 5.0 V whose edges each take 1.0 μs. In PWM the width is 10 μs plus 20 μs per volt. Noise of 0.20 V is picked up. Find the width for 2.5 V, and compare the worst errors for PAM (pulse height equal to the sample) and PWM. [5 marks]
**Width.** \(10 + 20 \times 2.5 = 60\,\mathrm{\mu s}\), inside the \(125\,\mathrm{\mu s}\) slot. [B1]

**PAM.** The 0.20 V adds directly to the sample: \(0.20/4.0 = 5\%\) of the range. [B1]

**PWM.** Each pulse starts on the clock, so only its closing edge carries the message. That edge changes by 5.0 V in 1.0 μs, so 0.20 V moves the crossing by \(1.0 \times 0.20/5.0 = 0.040\,\mathrm{\mu s}\). [M1] That is \(0.040/20 = 0.0020\,\mathrm{V}\), only 0.05% of the range. [A1]

**Decision.** PWM is a hundred times less affected here. PPM gains in the same way, and its short pulses use less power. [B1]
:::

## Pulse-code modulation

:::def Pulse-code modulation (PCM)
Sending an analogue signal as a stream of binary numbers: it is sampled, each sample is quantised and coded in binary, and the bits are sent one after another.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 340 290" role="img" aria-label="Block diagram of a PCM link. Transmitter, top to bottom: analogue input, low-pass filter, sample and hold, ADC, parallel-in serial-out register. The serial bits travel along a line to the receiver, bottom to top: Schmitt trigger, serial-in parallel-out register, DAC, low-pass filter, analogue output."><text class="tl tb" x="78" y="18" text-anchor="middle">transmitter</text><text class="tl tb" x="262" y="18" text-anchor="middle">receiver</text><rect class="f2 s-ink sw1" x="33" y="54" width="90" height="40"/><text class="tl" x="78" y="71" text-anchor="middle">low-pass</text><text class="tl" x="78" y="86" text-anchor="middle">filter</text><rect class="f2 s-ink sw1" x="217" y="54" width="90" height="40"/><text class="tl" x="262" y="71" text-anchor="middle">low-pass</text><text class="tl" x="262" y="86" text-anchor="middle">filter</text><path class="ln" d="M78 94L78 110" marker-end="url(#ahs)"/><path class="ln" d="M262 110L262 94" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="33" y="110" width="90" height="40"/><text class="tl" x="78" y="127" text-anchor="middle">sample</text><text class="tl" x="78" y="142" text-anchor="middle">and hold</text><rect class="f2 s-ink sw1" x="217" y="110" width="90" height="40"/><text class="tl" x="262" y="134.5" text-anchor="middle">DAC</text><path class="ln" d="M78 150L78 166" marker-end="url(#ahs)"/><path class="ln" d="M262 166L262 150" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="33" y="166" width="90" height="40"/><text class="tl" x="78" y="190.5" text-anchor="middle">ADC</text><rect class="f2 s-ink sw1" x="217" y="166" width="90" height="40"/><text class="tl" x="262" y="183" text-anchor="middle">SIPO</text><text class="tl" x="262" y="198" text-anchor="middle">register</text><path class="ln" d="M78 206L78 222" marker-end="url(#ahs)"/><path class="ln" d="M262 222L262 206" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="33" y="222" width="90" height="40"/><text class="tl" x="78" y="239" text-anchor="middle">PISO</text><text class="tl" x="78" y="254" text-anchor="middle">register</text><rect class="f2 s-ink sw1" x="217" y="222" width="90" height="40"/><text class="tl" x="262" y="239" text-anchor="middle">Schmitt</text><text class="tl" x="262" y="254" text-anchor="middle">trigger</text><path class="ln" d="M78 34L78 54" marker-end="url(#ahs)"/><text class="ts" x="88" y="44">input</text><path class="ln" d="M262 54L262 34" marker-end="url(#ahs)"/><text class="ts" x="272" y="44">output</text><path class="ln" d="M78 262L78 276 170 276"/><path class="ln" d="M170 276L262 276"/><path class="ln" d="M262 276L262 262" marker-end="url(#ahs)"/><text class="ts" x="170" y="268" text-anchor="middle">serial bits</text></svg><figcaption>A pulse-code modulation link: down the left is the transmitter, up the right is the receiver.</figcaption></figure>
:::

Follow one sample round the chain.

:::steps
1. The **low-pass filter** removes frequencies above half the sampling rate, to prevent aliasing.
2. The **sample and hold** captures the voltage and keeps it steady.
3. The **ADC** turns it into an \(n\)-bit number, all the bits at once.
4. A **PISO** shift register (parallel in, serial out) sends those bits one at a time down the line. Shift registers are built in [Digital electronics](#eng.digital).
5. The pulses arrive weakened and rounded. A **Schmitt trigger** restores clean 0s and 1s.
6. A **SIPO** register (serial in, parallel out) collects \(n\) bits back into one number.
7. The **DAC** turns the number into a voltage, and a second **low-pass filter** smooths the steps into the original wave.
:::

Three clocks keep the chain in step, and an exam block diagram shows them. The **sampling clock** opens the **sampling gate** (the switch inside the sample and hold) once per sample. The **PISO clock** runs \(n\) times faster, to send all \(n\) bits before the next sample. The **SIPO clock** in the receiver must run at the same rate as the PISO clock, or bits are missed or read twice.

:::eg A PCM telephone channel samples at 8.0 kHz with 8 bits. Find the bit rate, the time for each bit and the memory needed to record a 5.0 minute call.
**Bit rate:** \(8000 \times 8 = 64\,\mathrm{kbit/s}\) [M1] [A1]

**Time per bit:** \(1/64\,000 = 15.6\,\mathrm{\mu s}\) [A1]

**Memory:** \(64\,000 \times 300 = 1.92 \times 10^7\) bits, which is \(2.4\,\mathrm{MB}\) [M1] [A1]

**Check.** 8000 bytes a second for 300 s is 2.4 million bytes: with 8 bits, each sample is one byte.
:::

:::story The numbers that carried a voice
In the late 1930s Alec Reeves, a British engineer working at the Paris laboratories of International Telephone and Telegraph, invented pulse-code modulation. His idea was that speech sent as numbers could be cleaned of noise along the way, as long as one number could still be told from another. The electronics of his day were too large and costly to make it practical. Telephone companies began using PCM between exchanges in the 1960s, when transistors had made it cheap.
:::

## Optical fibres

An optical fibre is a thin glass thread that carries light pulses. The light stays inside because of **total internal reflection**, from [Waves](#phys.waves): the glass **core** has a slightly higher refractive index \(n_1\) than the **cladding** \(n_2\) around it, so light that meets the boundary at more than the critical angle \(\theta_c\), with \(\sin\theta_c = n_2/n_1\), is reflected back.

:::html
<figure class="fig small"><svg viewBox="0 0 340 150" role="img" aria-label="A section along an optical fibre. The core, refractive index n1, lies between layers of cladding, index n2. One ray runs straight along the axis. A second ray enters and reflects from the core boundary again and again in a zigzag."><rect class="f2 s-ink sw1" x="20" y="28" width="300" height="22"/><rect class="fp s-ink sw1" x="20" y="50" width="300" height="56"/><rect class="f2 s-ink sw1" x="20" y="106" width="300" height="22"/><path class="c2 sw2" d="M20 78L312 78" marker-end="url(#ahs)"/><path class="c1 sw2" marker-end="url(#ahs)" d="M20 78 44 54 92 102 140 54 188 102 236 54 284 102 300 86"/><text class="ts" x="170" y="44" text-anchor="middle">cladding, n₂</text><text class="ts" x="170" y="122" text-anchor="middle">cladding, n₂ &lt; n₁</text><text class="ts halo" x="92" y="71" text-anchor="middle">core, n₁</text><text class="tl" x="20" y="18">straight ray and zigzag ray</text><text class="ts" x="318" y="144" text-anchor="end">light travels this way →</text></svg><figcaption>Light trapped in the core by total internal reflection. The ray that zigzags most travels furthest, so a sharp pulse arrives spread out.</figcaption></figure>
:::

The infrared light used has a wavelength of about 850, 1310 or 1550 nm, where glass absorbs little. Modern fibre at 1550 nm loses only about 0.2 dB per kilometre, so a signal can travel tens of kilometres before it needs amplifying.

:::eg A fibre loses 0.20 dB/km. What fraction of the power leaves an 80 km length?
**Loss:** \(0.20 \times 80 = 16\,\mathrm{dB}\) [M1]

**Fraction:** \(10^{-16/10} = 0.025\) [M1] [A1]

About one fortieth of the power arrives.

**Decision.** A good receiver can still detect this, so no amplifier is needed within the 80 km.
:::

### Dispersion: why pulses spread

Loss is not the only limit. A pulse also spreads out in time, and once neighbouring pulses overlap, the receiver cannot tell them apart. This spreading is **dispersion**. In a wide core, light can take many paths, called **modes**: the straight one is short and a steep zigzag is long. Also, different wavelengths travel at slightly different speeds in glass (**material dispersion**).

:::proof The spread caused by different paths
A ray along the axis travels the length \(L\) in time \(Ln_1/c\).

The steepest ray meets the boundary at the critical angle. It makes an angle \(90^\circ - \theta_c\) with the axis.

Its path length is \(L/\cos(90^\circ - \theta_c) = L/\sin\theta_c = Ln_1/n_2\).

So it takes \(\dfrac{Ln_1}{c} \times \dfrac{n_1}{n_2}\).

The difference in arrival is \(\Delta t = \dfrac{Ln_1}{c}\left(\dfrac{n_1}{n_2} - 1\right)\).
:::

:::eg A multimode fibre has \(n_1 = 1.480\) and \(n_2 = 1.465\). Find the critical angle, the spread of a pulse after 1.0 km, and estimate the highest bit rate over that distance.
\(\theta_c = \sin^{-1}(1.465/1.480) = 81.8^\circ\) [B1]

\[\Delta t = \frac{1000 \times 1.480}{3.00 \times 10^8}\left(\frac{1.480}{1.465} - 1\right) = 5.05 \times 10^{-8}\,\mathrm{s}\] [M1] [A1]

That is about 50 ns. Pulses must be at least this far apart, so the rate is at most about \(1/\Delta t = 20\,\mathrm{Mbit/s}\) over 1 km, and a tenth of that over 10 km. [M1] [A1]

**Decision.** Good enough for a link inside a building, not for a trunk line.
:::

A **single-mode** fibre has a core about 9 µm across, so narrow that only one path is possible and this spreading vanishes. It carries the long-distance traffic. **Multimode** fibre, with a core of 50 µm or more, is easier to join and uses cheaper light sources, so it serves short links within a building.

:::cols
:::col Why fibre wins
- Very wide bandwidth and low loss.
- No electrical interference in or out, and it does not spark.
- Thin and light, and hard to tap.
:::
:::col What it costs
- Joining and splicing need care and special tools.
- Lasers and detectors at each end.
- It carries no electrical power to the far end.
:::
:::

## Wireless links

A radio link sends the message on a carrier through the air. An aerial works best when its size matches the wavelength, typically a quarter of it.

:::eg Find the wavelength of a 2.4 GHz signal and the length of a quarter-wave aerial.
\(\lambda = c/f = 3.00 \times 10^8/2.4 \times 10^9 = 0.125\,\mathrm{m}\) [M1] [A1]

A quarter of this is 31 mm. [B1]

**Decision.** It fits inside a phone, so no external aerial is needed.
:::

### The regions of the radio spectrum

The **radio spectrum** is the whole range of frequencies used for wireless links. It is divided into regions, each ten times higher in frequency than the one before.

| Region | Frequencies | Width | Typical uses |
|---|---|---|---|
| LF | 30–300 kHz | 270 kHz | long-wave radio, time signals |
| MF | 0.3–3 MHz | 2.7 MHz | medium-wave radio |
| HF | 3–30 MHz | 27 MHz | short-wave radio over long distances |
| VHF | 30–300 MHz | 270 MHz | FM and DAB radio, aircraft |
| UHF | 0.3–3 GHz | 2.7 GHz | television, mobile phones, GPS, Wi-Fi, Bluetooth |
| SHF | 3–30 GHz | 27 GHz | satellite links, radar, faster Wi-Fi |

The letters stand for low, medium, high, very high, ultra high and super high frequency. **Microwaves** usually means frequencies from about 1 GHz upwards, so the name covers the top of UHF and all of SHF.

Look at the width column. Every station needs its own **channel**, a band of frequencies at least as wide as its signal: about 9 kHz for medium-wave AM, 200 kHz for an FM station, 8 MHz for a television multiplex and 20 MHz or more for Wi-Fi.

:::key Why wide-band services use high carriers
\[\text{number of channels} = \frac{\text{width of the band}}{\text{width of one channel}}\]
Each region is ten times wider than the one below, so it holds ten times as many channels of a given size. A wide-band service fits only where the carrier frequency is high.
:::

:::eg Medium-wave stations in Europe have carriers every 9 kHz from 531 to 1602 kHz. (a) Find the number of carrier frequencies. (b) Find how many 200 kHz FM channels would fit in the whole MF region, and in the broadcast band from 87.5 to 108 MHz. [5 marks]
**(a)** \((1602 - 531)/9 = 119\) gaps, so **120** carriers. [M1] [A1]

**(b)** MF: \(2700/200 = 13.5\), so 13 channels. [B1]

VHF band: \((108 - 87.5)/0.200 = 102.5\), so 102 channels. [M1] [A1]

**Decision.** A slice of VHF holds eight times as many FM stations as the whole of MF. FM belongs at VHF.
:::

### Short-range links

Four short-range systems turn up everywhere.

| Link | Frequency | Typical range | What it is for |
|---|---|---|---|
| RFID | 125 kHz, 13.56 MHz or about 865 MHz | centimetres to metres | tags read by a reader: stock, pets, door keys |
| NFC | 13.56 MHz | a few centimetres | contactless payment, tapping a phone |
| Bluetooth | 2.4 GHz | about 10 m | earphones, watches, keyboards |
| Wi-Fi | 2.4, 5 and 6 GHz | tens of metres indoors | fast network access |

A **passive RFID tag** has no battery: the reader's field powers its chip, which sends back its number. **NFC** is a close-range kind of RFID at 13.56 MHz. Its wavelength is 22 m, far longer than the gap, so the two coils are coupled by their magnetic field rather than by a travelling wave. **Bluetooth** hops between 79 narrow channels many hundreds of times a second, so interference on one channel costs only a moment. **Wi-Fi** carries much more data, at the cost of more power. How these links form networks is covered in [Networks](#cs.networks).

:::eg Choose a wireless link for (a) a library book that must be counted out at a desk, (b) wireless earphones, and (c) a laptop streaming video.
(a) **RFID**: a cheap passive tag in each book, with no battery, read at a few centimetres to a metre. [B1]

(b) **Bluetooth**: moderate data rate, about 10 m, low power from a small battery. [B1]

(c) **Wi-Fi**: the highest data rate, with mains or laptop power to spend. [B1]

**Decision.** Match the range, the data rate and the power available; the fastest link is not always the best.
:::

:::board
Eduqas A Level Electronics prints the channel rule, the maximum data rate, both decibel formulae, the depth of modulation, \(\beta\), the FM bandwidth and the ADC resolution (range ÷ \(2^n\)) in its Data Booklet. Know what each symbol means and when each applies.
:::

:::eg Spot the error: a signal of 2.5 V rms sits with 5.0 mV rms of noise. An amplifier of gain 30 dB amplifies both equally. Find the SNR before and after.
A student wrote this answer.

Line 1: \(\text{SNR} = 10\log_{10}(2.5/0.0050) = 27\,\mathrm{dB}\)

Line 2: the amplifier raises signal and noise by the same factor, so the SNR after it is still 27 dB.

**Line 1 is wrong: these are voltages, so the formula is \(20\log_{10}\), not \(10\log_{10}\)** [M0] [A0]. Line 2 is correct reasoning [B1].

Correct working: \(20\log_{10}500 = 54.0\,\mathrm{dB}\) [M1] [A1], both before and after the amplifier.

Check: power goes as voltage squared, so a voltage ratio of 500 is a power ratio of 250 000, and \(10\log_{10}250\,000 = 54\).
:::

:::try Practice
Q: A vibration sensor gives frequencies up to 1.8 kHz. What is the lowest sampling rate?
A: \(2 \times 1.8 = 3.6\,\mathrm{kHz}\); in practice a little more, say 5 kHz, to leave room for the filter.
Q: A 13 kHz tone is sampled at 20 kHz. What frequency appears?
A: \(20 - 13 = 7\,\mathrm{kHz}\).
Q: A 12-bit converter has a range of −2.5 to +2.5 V. Find its resolution.
A: \(5.0/4096 = 1.22\,\mathrm{mV}\).
Q: How many resistors and comparators are in a 6-bit flash converter?
A: \(2^6 = 64\) resistors and \(2^6 - 1 = 63\) comparators.
Q: Four sensors are each sampled 500 times a second with 12 bits. What is the data rate?
A: \(4 \times 500 \times 12 = 24\,\mathrm{kbit/s}\).
Q: An amplifier takes in 2.0 mW and gives out 500 mW. Find its gain.
A: \(10\log_{10}(500/2.0) = 10\log_{10}250 = 24.0\,\mathrm{dB}\).
Q: The envelope of an AM wave swings between 8.0 V and 3.0 V. Find the depth of modulation.
A: \(m = (8.0 - 3.0)/(8.0 + 3.0) \times 100 = 45.5\%\).
Q: A two-way radio has a deviation of 5.0 kHz and sends a 3.0 kHz tone. Find \(\beta\) and the bandwidth.
A: \(\beta = 5.0/3.0 = 1.67\); bandwidth \(= 2(5.0 + 3.0) = 16\,\mathrm{kHz}\).
Q: A 1.0 MHz band is split into 25 kHz channels. How many are there, and what is the greatest data rate in each?
A: \(1000/25 = 40\) channels, each up to \(50\,\mathrm{kbit/s}\).
Q: A fibre 40 km long loses 0.25 dB/km. What fraction of the power arrives?
A: Loss \(= 10\,\mathrm{dB}\), so one tenth.
Q: A square wave has a frequency of 400 Hz. Which of 800 Hz, 1.2 kHz and 2.0 kHz appear in its spectrum?
A: 1.2 kHz (third harmonic) and 2.0 kHz (fifth). 800 Hz is an even harmonic, which a square wave does not contain.
Q: What signal-to-noise ratio can an ideal 10-bit converter reach with a full-scale sine wave?
A: \(6.02 \times 10 + 1.76 = 62.0\,\mathrm{dB}\).
Q: A 10-bit digital-ramp converter has a 2.0 MHz clock. What is its longest conversion time?
A: \((2^{10} - 1) \times 0.5\,\mathrm{\mu s} = 512\,\mathrm{\mu s}\).
Q: Twelve channels, each 4.0 kHz wide, are sent by FDM with 0.50 kHz guard bands. What total bandwidth is needed?
A: \(12 \times 4.0 + 11 \times 0.50 = 53.5\,\mathrm{kHz}\).
Q: A farm wants to read soil sensors 200 m from the house. Why are NFC and Bluetooth poor choices?
A: NFC reaches only a few centimetres and Bluetooth typically about 10 m, so neither covers 200 m. A longer-range radio link, or relaying stations, is needed.
Q: Name the five parts of a communication system in order, with an example of a channel.
A: Input transducer, transmitter, channel, receiver, output transducer. A channel could be a copper cable, an optical fibre or radio through the air.
Q: In a PCM link, what do the PISO register and the SIPO register each do?
A: The PISO sends the bits of each sample one at a time down the line; the SIPO collects them again into a whole number for the DAC.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State two advantages of sending a message digitally, and explain one of them.
A: Noise can be removed by regeneration [B1]; several signals can share one channel, or errors can be detected, or data can be stored and encrypted [B1]. Regeneration works because the receiver only decides whether each pulse is a 0 or a 1, so noise smaller than the gap between levels has no effect on the rebuilt signal [B1].
Q: [4 marks] ★ A signal has frequencies up to 6.0 kHz and is sampled at 10 kHz without a filter. (a) State the lowest sampling rate that would avoid aliasing. (b) Find the frequency at which the 6.0 kHz part appears. (c) State what should be added and where.
A: (a) \(12\,\mathrm{kHz}\) [B1]
(b) \(10 - 6.0 = 4.0\,\mathrm{kHz}\) [M1] [A1]
(c) A low-pass (anti-aliasing) filter before the converter, or a sampling rate above 12 kHz [B1]
Q: [5 marks] ★★ (#cs.data) An 8-bit converter has a range of 0 to 2.56 V and gives the number of whole steps below the input. It samples at 22 kHz. Find (a) its resolution, (b) its output in binary for 1.234 V, (c) its data rate.
A: (a) \(2.56/256 = 10\,\mathrm{mV}\) [M1] [A1]
(b) 123 whole steps, which is 01111011 [M1] [A1]
(c) \(22\,000 \times 8 = 176\,\mathrm{kbit/s}\) [B1]
Q: [6 marks] ★★ A 4-bit weighted DAC has input resistors of 10, 20, 40 and 80 kΩ, \(R_F = 8.2\,\mathrm{k\Omega}\) and logic 1 at 3.3 V. Calculate the output for 1101, the size of one step and the full-scale output.
H: Use one current term for each bit that is 1.
A: \(V_{out} = -3.3 \times 8.2 \times \left(\dfrac{1}{10} + \dfrac{1}{20} + \dfrac{1}{80}\right)\) [M1] \(= -4.40\,\mathrm{V}\) [A1]
Step \(= 3.3 \times 8.2/80\) [M1] \(= 0.338\,\mathrm{V}\) [A1]
Full scale \(= 15 \times 0.338\) [M1] \(= -5.07\,\mathrm{V}\) [A1]
Q: [6 marks] ★★ A 10 mW optical transmitter drives 25 km of fibre that loses 0.30 dB/km, with two connectors of 0.40 dB each. At the receiver the noise power is 0.50 µW. Calculate the total loss, the received power and the signal-to-noise ratio.
H: Add all the losses in decibels first.
A: Loss \(= 25 \times 0.30 + 2 \times 0.40\) [M1] \(= 8.3\,\mathrm{dB}\) [A1]
Power \(= 10 \times 10^{-0.83}\) [M1] \(= 1.48\,\mathrm{mW}\) [A1]
SNR \(= 10\log_{10}(1.48 \times 10^{-3}/0.50 \times 10^{-6})\) [M1] \(= 34.7\,\mathrm{dB}\) [A1]
Q: [7 marks] ★★★ A North American trunk line carries 24 channels by TDM. Each is sampled at 8.0 kHz with 8 bits, and each frame has one extra framing bit. Calculate (a) the number of bits in a frame, (b) the bit rate, (c) the smallest bandwidth that could carry it, using maximum data rate = 2 × bandwidth, and (d) the duration of one bit.
H: There is one frame for each sample of each channel: 8000 frames a second.
A: (a) \(24 \times 8 + 1 = 193\) bits [M1] [A1]
(b) \(193 \times 8000 = 1.544\,\mathrm{Mbit/s}\) [M1] [A1]
(c) \(1.544/2 = 0.772\,\mathrm{MHz}\) [M1] [A1]
(d) \(1/1.544 \times 10^6 = 0.648\,\mathrm{\mu s}\) [A1]
Q: [7 marks] ★★★ A long-wave AM station sends audio up to 5.0 kHz on a carrier of 200 kHz. Its envelope swings between 9.0 V and 1.0 V. (a) Calculate the depth of modulation. (b) State the range of frequencies sent and the bandwidth. (c) Stations in the band from 150 to 280 kHz are spaced by the bandwidth. How many fit? (d) Explain what happens if the audio is made much louder.
H: The highest audio frequency sets the side frequencies furthest from the carrier.
A: (a) \(m = (9.0 - 1.0)/(9.0 + 1.0) \times 100\) [M1] \(= 80\%\) [A1]
(b) 195 to 205 kHz, a bandwidth of 10 kHz [B1]
(c) \((280 - 150)/10\) [M1] \(= 13\) [A1]
(d) The depth passes 100%, the envelope would need to go below zero and folds over [B1], so the receiver reproduces a distorted version of the message [B1]
Q: [8 marks] ★★★ A bearing monitor must record vibration up to 400 Hz from a sensor circuit with a 0 to 3.3 V output, telling apart changes of 5 mV. (a) Choose a sampling rate and a number of bits, with reasons. (b) Calculate the data rate. (c) An RC anti-aliasing filter uses \(C = 100\,\mathrm{nF}\); choose \(R\) from the E24 values for a break frequency near 450 Hz. (d) How long can 1.0 MB of memory record?
H: The steps needed are the range divided by the smallest change.
H: \(f_b = 1/(2\pi RC)\).
A: (a) At least 800 Hz; choose 1000 Hz, leaving room for the filter [B1]. \(3.3/0.005 = 660\) steps [M1], so 10 bits (1024 steps) [A1]
(b) \(1000 \times 10 = 10\,\mathrm{kbit/s}\) [B1]
(c) \(R = \dfrac{1}{2\pi \times 450 \times 100 \times 10^{-9}} = 3.54\,\mathrm{k\Omega}\) [M1], so choose 3.6 kΩ, giving 442 Hz [A1]
(d) \(1.0 \times 10^6 \times 8 = 8.0 \times 10^6\) bits [M1], lasting \(800\,\mathrm{s}\) [A1]
Q: [6 marks] ★★ A 0 to 10 V signal is sent as identical pulses, each delayed from the start of its time slot by 2.0 μs plus 4.0 μs per volt. There are 20 000 slots a second. The pulses are 5.0 V high with a rise time of 0.50 μs, and 0.10 V of noise is picked up. (a) Name this type of modulation. (b) Find the delay for 6.5 V and check that the largest delay fits in a slot. (c) Find the voltage error caused by the noise. (d) Explain why PAM would be affected more.
H: One slot lasts \(1/20\,000\) s.
H: Find the time by which the noise moves an edge, then turn it into volts.
A: (a) Pulse position modulation. [B1]

(b) \(2.0 + 4.0 \times 6.5 = 28\,\mathrm{\mu s}\). The largest is 42 μs, inside the 50 μs slot. [B1]

(c) The edge moves by \(0.50 \times 0.10/5.0 = 0.010\,\mathrm{\mu s}\) [M1], which is \(0.010/4.0 = 2.5\,\mathrm{mV}\). [A1]

(d) In PAM the height carries the message, so noise on the height adds straight to it [B1]; in PPM the receiver restores the height and reads only the timing. [B1]
Q: [4 marks] ★★ Television in the UK uses multiplexes 8 MHz wide in the band from 470 to 694 MHz. (a) Find how many fit. (b) Find how many would fit in the whole HF region, and explain why television is sent at UHF.
H: HF runs from 3 to 30 MHz.
A: (a) \((694 - 470)/8\) [M1] \(= 28\). [A1]

(b) \(27/8 = 3.4\), so only 3 [B1]. UHF is far wider, so only there is room for many wide channels. [B1]
:::

:::try Stretch for A*
Q: [6 marks] ★★★ A multimode fibre with \(n_1 = 1.465\) and \(n_2 = 1.460\) must carry 100 Mbit/s. Using the path-difference spread, estimate the greatest length. Explain what a designer would do for a longer link.
H: The spread must not exceed the time between bits.
H: Find the spread per kilometre first.
A: Spread per km \(= \dfrac{1000 \times 1.465}{3.00 \times 10^8}\left(\dfrac{1.465}{1.460} - 1\right) = 16.7\,\mathrm{ns}\) [M1] [A1]
Time per bit \(= 10\,\mathrm{ns}\) [B1]
Length \(= 10/16.7 = 0.60\,\mathrm{km}\) [M1] [A1]
For a longer link use single-mode fibre, which allows only one path (or fibre with a graded index, which evens out the paths) [B1]
Q: [7 marks] ★★★ A wheel with 8 identical spokes is filmed at 24 frames a second. (a) At what rotation rates, below 4 rev/s, does it seem to stand still? (b) It turns at 2.8 rev/s. Describe what the film shows, with a figure for the apparent rate.
H: The camera samples the spoke pattern, which repeats 8 times each revolution.
H: A pattern frequency a little below \(f_s\) looks like a slow motion backwards.
A: (a) The pattern repeats at \(8f\) per second. It looks still when \(8f\) is a whole multiple of 24 [M1], so at \(f = 3\,\mathrm{rev/s}\) [A1] (and not at any other rate below 4 rev/s, apart from 0)
(b) \(8 \times 2.8 = 22.4\) per second [M1], which is below 24 by 1.6, so it appears as 1.6 pattern steps per second [A1]
Because the true frequency is below \(f_s\), the spokes appear to move **backwards** [B1], at \(1.6/8 = 0.20\,\mathrm{rev/s}\) [M1] [A1]
:::

:::quiz
? A 9 kHz tone is sampled at 12 kHz. Which frequency appears in the output?
- 9 kHz
- 6 kHz
+ 3 kHz
- 21 kHz
> 9 kHz is above the Nyquist frequency of 6 kHz, so it aliases to 12 − 9 = 3 kHz.

? How many comparators does a 4-bit flash converter need?
- 4
- 8
+ 15
- 16
> One for each of the 2⁴ − 1 = 15 thresholds. Sixteen resistors, but fifteen comparators.

? Which spectrum does a square wave of frequency f have?
- f only
- f, 2f, 3f, 4f and so on
+ f, 3f, 5f, 7f and so on
- 2f, 4f, 6f and so on
> A square wave contains the fundamental and the odd harmonics, with amplitudes falling as 1/n.

? Stages with gains of +30 dB, −18 dB and +10 dB are joined. The overall gain is
+ 22 dB
- 58 dB
- 540 dB
- −5400 dB
> Decibels add: 30 − 18 + 10 = 22 dB. Multiplying them is meaningless.

? An anti-aliasing filter is placed
- after the DAC, to remove noise
+ before the ADC, to remove high frequencies
- after the ADC, to remove the alias
- before the sensor, to protect it
> Once sampled, an alias looks like a real signal, so high frequencies must be removed first.

? An FM transmitter's bandwidth depends mainly on
- the carrier frequency
- the carrier's amplitude
+ the frequency deviation
- the number of listeners
> Carson's rule gives 2(Δf + f), and the deviation is usually the larger term.

? A 1% error in the largest-bit resistor matters most in
- a 4-bit DAC
- a 6-bit DAC
- an 8-bit DAC
+ a 12-bit DAC
> The top bit of a 12-bit converter is worth 2048 steps, so 1% is about 20 steps.

? In a PCM link, the Schmitt trigger at the receiver
+ rebuilds clean pulses from weakened ones
- turns the serial bits into a number
- turns the number into a voltage
- removes frequencies above half the sampling rate
> Its two thresholds ignore small noise, so it regenerates the 0s and 1s. The SIPO register and the DAC do the other jobs.

? Why is single-mode fibre used for long distances?
- it is cheaper to join
- its core is very wide
- it needs no light source
+ only one path is possible, so pulses spread little
> Its narrow core removes the spreading caused by different paths, so higher bit rates travel further.
:::

:::checklist What you can now do
- [ ] I can compare analogue and digital signals, and describe a signal by its waveform and its spectrum.
- [ ] I can use the sampling theorem, find alias frequencies and explain the anti-aliasing filter.
- [ ] I can calculate resolution and data rate and describe quantisation noise.
- [ ] I can explain summing-amplifier DACs, flash ADCs and digital-ramp ADCs, and choose between them.
- [ ] I can describe a communication system and use bandwidth, data rate, decibels, attenuation and signal-to-noise ratio.
- [ ] I can explain AM and FM and calculate depth of modulation, \(\beta\) and bandwidth.
- [ ] I can explain FDM, TDM and pulse-code modulation, with calculations.
- [ ] I can describe optical fibre links and RFID, NFC, Bluetooth and Wi-Fi.
- [ ] I can recognise PAM, PWM and PPM and explain why two of them resist noise better.
- [ ] I can name the regions of the radio spectrum and their uses, and work out how many channels a band holds.
:::

## Limits of the model

- Real converters also have gain, offset and linearity errors, and timing jitter; a 16-bit chip rarely delivers 98 dB.
- Real filters cannot cut off sharply, so designers sample well above \(2f_{\max}\) and finish the filtering in software.
- The data rate limit \(2B\) is for two levels and no noise. The Shannon limit, taught at university, says how noise sets the true maximum when many levels are used.
- Optical fibre losses also include bends and connectors, and very long links need dispersion compensation.

:::recap
- A signal can be described by its waveform or its spectrum. A square wave holds odd harmonics.
- Sample at \(f_s \ge 2f_{\max}\). A frequency above \(f_s/2\) aliases to \(\lvert f - kf_s\rvert\): filter it out before sampling.
- Resolution \(= \text{range}/2^n\); each bit adds about 6 dB of SNR. Data rate \(= f_s n \times\) channels.
- Weighted DAC: a summing amplifier with \(R, 2R, 4R, 8R\). Flash ADC: \(2^n - 1\) comparators, fast. Ramp ADC: one comparator, up to \(2^n\) pulses.
- Decibels add. \(10\log\) for powers, \(20\log\) for voltages.
- AM: \(m = (V_{\max} - V_{\min})/(V_{\max} + V_{\min})\), bandwidth \(2f_i\). FM: \(\beta = \Delta f_c/f_i\), bandwidth \(2(\Delta f_c + f_i)\).
- FDM shares frequencies, TDM shares time; PCM is filter, sample, code, send, regenerate, decode, filter.
- Fibre: total internal reflection; loss in dB/km; dispersion limits the bit rate; single-mode for distance.
- Pulse modulation: PAM changes height, PWM width, PPM delay. PWM and PPM resist noise because only the timing counts.
- LF, MF, HF, VHF, UHF, SHF: each ten times higher and wider. Wide channels need high carriers.
:::

:::links
- watch: [The Fourier transform](https://www.3blue1brown.com/lessons/fourier-transforms/) · 3Blue1Brown · why a signal can be split into frequencies
- explore: [Circles, sines and signals](https://jackschaedler.github.io/circles-sines-signals/) · Jack Schaedler · interactive sampling and spectra
- explore: [Fourier: making waves](https://phet.colorado.edu/en/simulations/fourier-making-waves) · PhET · build a square wave from harmonics
- practise: [Eduqas Electronics past papers](https://www.savemyexams.com/a-level/engineering/wjec-eduqas/electronics/past-papers/) · Save My Exams · communication and conversion questions in real papers [unofficial]
- read: [Eduqas Electronics qualification page](https://www.eduqas.co.uk/qualifications/electronics-asa-level/) · Eduqas · specification and Data Booklet

Links checked 23 December 2026.
:::

Next: [Digital electronics](#eng.digital)
