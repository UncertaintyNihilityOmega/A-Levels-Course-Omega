@chapter eng.micro
@title Microcontrollers and programming
@level a2
@paper Eduqas Electronics Component 2 (section 3) · H404 section 6.5 · First-year degree: programming
@time 8–10 hours
@summary A washing machine, a bicycle light and a lift door each contain a small computer that reads switches and sensors and drives outputs. You will learn what is inside it, how to turn a task into a flowchart and a program in Arduino C and in PIC assembler, how to time things, how to react quickly, and how to make the result safe.

:::why
Most engineered products now decide things for themselves, and the part that decides is usually a **microcontroller** costing less than a sandwich. Mechanical, electrical and civil engineers all meet one, in a robot, a test rig or a bridge monitor. If you can describe a task exactly enough to program it, you can also check what somebody else's program will do when a sensor fails.
:::

## Before you start

You need variables, `if` and loops from [Programming basics](#cs.programming), binary numbers from [Data representation](#cs.data), and the LED and transistor circuits of [Diodes, transistors and power supplies](#eng.electronics). A little of the processor idea from [Processor fundamentals](#cs.processor) helps but is not essential.

:::try Warm-up
Q: (#cs.data) Write the binary number 1010 0110 in decimal.
A: \(128 + 32 + 4 + 2 = 166\).
Q: (#eng.electronics) An LED drops 2.0 V and is to carry 10 mA from a 5.0 V pin. Find the series resistor.
A: \(R = (5.0 - 2.0)/0.010 = 300\,\Omega\), so use 300 Ω (an E24 value).
Q: (#cs.programming) What does a `while` loop do?
A: It repeats its block as long as its condition is true, testing the condition before each pass.
:::

## A computer on one chip

A laptop has a processor on one chip, memory on others, and dozens of other chips around them. A toaster cannot afford that. It needs one small, cheap part that holds everything.

:::def Microcontroller
A single integrated circuit containing a processor, memory and input and output circuits, designed to control one device by running a stored program.
:::

:::html
<figure class="fig small"><svg viewBox="0 0 330 250" role="img" aria-label="Block diagram of a microcontroller. The CPU at the top is joined by a bus to flash program memory, SRAM, EEPROM and the clock on the left, and to input and output ports, timers, the analogue to digital converter and the serial links on the right. A reset block feeds the CPU."><rect class="f1 s-ink sw1" x="110" y="10" width="110" height="34"/><text class="tl" x="165" y="31" text-anchor="middle">CPU</text><rect class="f2 s-ink sw1" x="250" y="10" width="66" height="34"/><text class="tl" x="283" y="31" text-anchor="middle">reset</text><path class="ln" d="M250 27L224 27" marker-end="url(#ahs)"/><path class="ln thick" d="M165 44L165 229"/><text class="tl" x="173" y="62">bus</text><rect class="f2 s-ink sw1" x="10" y="74" width="128" height="32"/><text class="tl" x="74" y="94" text-anchor="middle">flash: program</text><rect class="f2 s-ink sw1" x="192" y="74" width="124" height="32"/><text class="tl" x="254" y="94" text-anchor="middle">I/O ports</text><path class="ln" d="M138 90L165 90"/><path class="ln" d="M165 90L192 90"/><rect class="f2 s-ink sw1" x="10" y="120" width="128" height="32"/><text class="tl" x="74" y="140" text-anchor="middle">SRAM: variables</text><rect class="f2 s-ink sw1" x="192" y="120" width="124" height="32"/><text class="tl" x="254" y="140" text-anchor="middle">timers</text><path class="ln" d="M138 136L165 136"/><path class="ln" d="M165 136L192 136"/><rect class="f2 s-ink sw1" x="10" y="166" width="128" height="32"/><text class="tl" x="74" y="186" text-anchor="middle">EEPROM: settings</text><rect class="f2 s-ink sw1" x="192" y="166" width="124" height="32"/><text class="tl" x="254" y="186" text-anchor="middle">ADC</text><path class="ln" d="M138 182L165 182"/><path class="ln" d="M165 182L192 182"/><rect class="f2 s-ink sw1" x="10" y="212" width="128" height="32"/><text class="tl" x="74" y="232" text-anchor="middle">clock</text><rect class="f2 s-ink sw1" x="192" y="212" width="124" height="32"/><text class="tl" x="254" y="232" text-anchor="middle">serial links</text><path class="ln" d="M138 228L165 228"/><path class="ln" d="M165 228L192 228"/></svg><figcaption>Inside a microcontroller. The processor reaches every other part over a shared set of wires, the bus.</figcaption></figure>
:::

The **CPU** (central processing unit) fetches one instruction at a time from memory, works out what it says, and carries it out, as in [Processor fundamentals](#cs.processor). The **clock** is a steady square wave that paces it. A 16 MHz clock ticks 16 million times a second.

### Three kinds of memory

A microcontroller has three separate memories, and choosing the wrong one for a job is a real design mistake.

:::def Flash memory
Non-volatile memory that holds the program. It keeps its contents without power and is rewritten only when you load a new program.
:::

:::def SRAM (static random access memory)
Volatile memory that holds the variables while the program runs. It is fast, small, and emptied when power is lost.
:::

:::def EEPROM
Electrically erasable programmable read-only memory: non-volatile memory that the running program can rewrite a byte at a time, used for settings that must survive a power cut.
:::

**Non-volatile** means the contents stay when the power goes; **volatile** means they are lost.

This chapter uses two common chips. The **ATmega328P** is the chip on the Arduino Uno board. The **PIC16F88** is the chip used for assembler in A Level Electronics.

| Feature | ATmega328P (Arduino Uno) | PIC16F88 |
|---|---|---|
| Flash | 32 KB | 4K instructions |
| SRAM | 2 KB | 368 bytes |
| EEPROM | 1 KB | 256 bytes |
| Clock used here | 16 MHz | 4 MHz |
| ADC | 10 bit | 10 bit |

These memories are tiny compared with a laptop's. Two thousand bytes of SRAM will not hold one photograph, but it is plenty for a kettle.

### Ports, timers, converters and links

- **Ports.** A port is a group of pins read or written together, usually up to eight. Each pin can be set as an input or an output, and then carries a logic 0 or 1, as in [Digital electronics](#eng.digital).
- **Timers.** A timer is a counter driven by the clock. It runs on its own while the program does other work, and can flag when it overflows or make a repeating pulse.
- **ADC** (analogue-to-digital converter). It turns a voltage on a pin into a number. A 10-bit ADC gives \(2^{10} = 1024\) codes.
- **Serial links** send data one bit after another, using few wires. The **UART** joins two devices with a transmit and a receive wire at an agreed speed (the **baud rate**). **I²C** uses two wires, data and clock, shared by many chips, each with its own address. **SPI** uses four wires and is faster.
- **Reset** makes the program start again from the beginning. It happens at power-on, when a reset pin is pulled low, when the supply sags (a **brown-out**), or when a watchdog timer runs out (see the safety section).

A PIC16F88 carries out most instructions in one **instruction cycle**, which is four clock periods; a jump takes two. With a 4 MHz clock one cycle is exactly 1 μs, which makes timing sums easy.

:::eg A UART runs at 9600 baud. Each byte is sent as 10 bits: a start bit, 8 data bits and a stop bit. A program sends a 30-character message once a second. How long does each message take, and is this a problem for a loop that should respond within 10 ms?
**Time per message.** \(30 \times 10 = 300\) bits, so the time is \(300/9600 = 0.03125\,\mathrm{s}\) [M1]
\(= 31\,\mathrm{ms}\) [A1]

**Fraction of time.** \(31\,\mathrm{ms}\) in every second is 3.1% of the time. [B1]

**Decision.** The average load is small, but if the program waits for the message to finish, the loop stalls for about 31 ms, three times the 10 ms limit. Send the message in the background (the Arduino serial library has a **buffer** that does this for short messages: a store where the bytes wait while they are sent, not the buffer amplifier of [Op-amps and filters](#eng.opamps)), or shorten it, or raise the baud rate to 115 200, where it takes \(300/115\,200 = 2.6\,\mathrm{ms}\). [B1]
:::

:::eg A weather logger on an ATmega328P saves a 2-byte reading to EEPROM every 10 s. The data sheet rates each EEPROM location at 100 000 writes. Compare writing to the same two bytes each time with spreading the readings over all 1024 bytes.
**Same location.** It lasts 100 000 writes \(\times 10\,\mathrm{s} = 1.0 \times 10^6\,\mathrm{s}\) [M1]
\(= 11.6\) days [A1]

**Spread out.** 1024 bytes hold 512 readings of 2 bytes, so each location is written once every 512 readings. [B1]
The life becomes \(512 \times 1.0 \times 10^6 = 5.12 \times 10^8\,\mathrm{s}\) [M1]
\(= 16.2\) years [A1]

**Decision.** Spread the writes (called **wear levelling**). The single-location design would fail within a fortnight, long after the test on the bench had passed.
:::

## From a task to a program

Before writing code, an engineer lists three things: what goes in, what comes out, and what should happen.

:::def Algorithm
A finite list of unambiguous steps that solves a task. A flowchart and a program are two ways of writing one down.
:::

Take the task "switch an LED on while a button is pressed". The input is the button. The output is the LED. The process is "copy the state of the button to the LED, again and again".

### Wiring the input: pull-ups

A digital input reads **HIGH** (1) or **LOW** (0). An input pin connected to nothing is **floating**: it picks up stray charge and reads 0 or 1 at random.

:::def Pull-up resistor
A resistor from an input pin to the positive supply, so the pin reads HIGH whenever nothing else is driving it. A button from the pin to 0 V then pulls it LOW when pressed.
:::

So with a pull-up, **pressed reads 0** and released reads 1. This is the usual wiring, and it surprises everyone once. A **pull-down** resistor to 0 V works the other way. The resistor is usually about 10 kΩ. Many chips also have pull-ups built in, which you can switch on from the program.

The LED is wired from an output pin through a series resistor to 0 V, so writing 1 lights it. An output pin can supply only a small current: about 20 mA on an Arduino Uno. Motors and lamps need a transistor or relay, as in [Diodes, transistors and power supplies](#eng.electronics).

:::eg A fridge-door alarm should beep if the door is left open for more than 30 s, and stop as soon as the door shuts. Choose the input, the outputs and the process.
**Input.** A magnetic switch on the door, from the pin to 0 V, with a pull-up. A magnet in the door holds it closed, so **shut reads 0 and open reads 1**. [B1]

**Outputs.** A buzzer through a transistor, since a buzzer may draw more than a pin can give. [B1]

**Process.** Read the switch. If shut, reset the open time to zero and silence the buzzer. If open, count the time, and sound the buzzer once it passes 30 s. Repeat. [M1] [A1]

**Check the failure.** If the switch wire breaks, the pin reads 1, the same as "open", so the alarm sounds. A broken wire is noticed, not hidden. That is a good choice, and it came from deciding which way round the switch should work.
:::

### Flowcharts

A **flowchart** draws an [algorithm](#cs.algorithms) as boxes joined by arrows. Four shapes are enough.

:::html
<figure class="fig small"><svg viewBox="0 0 330 110" role="img" aria-label="Four flowchart symbols with their names: a rounded box for start or stop, a parallelogram for input or output, a rectangle for a process and a diamond for a decision."><rect class="f2 s-ink sw1" x="42" y="9" width="80" height="26" rx="13"/><text class="tl" x="82" y="26" text-anchor="middle">Start</text><text class="ts" x="82" y="50" text-anchor="middle">start or stop</text><path class="f2 s-ink sw1" d="M211 9L299 9 281 35 193 35Z"/><text class="tl" x="246" y="26" text-anchor="middle">Read pin</text><text class="ts" x="246" y="50" text-anchor="middle">input or output</text><rect class="f2 s-ink sw1" x="40" y="63" width="84" height="26"/><text class="tl" x="82" y="80" text-anchor="middle">count + 1</text><text class="ts" x="82" y="104" text-anchor="middle">process</text><path class="f1 s-ink sw1" d="M200 76L246 59 292 76 246 93Z"/><text class="tl" x="246" y="80" text-anchor="middle">≥ 5?</text><text class="ts" x="246" y="105" text-anchor="middle">decision</text></svg><figcaption>The four symbols you need: rounded ends for start and stop, a slanted box for input and output, a rectangle for a process, a diamond for a decision.</figcaption></figure>
<figure class="fig small"><svg viewBox="0 0 300 318" role="img" aria-label="Flowchart. Start, set up the pins, read the button, then the decision: pressed? Yes leads down to LED on. No leads right to LED off. Both paths return to read the button."><rect class="f2 s-ink sw1" x="78" y="5" width="84" height="26" rx="13"/><text class="tl" x="120" y="22" text-anchor="middle">Start</text><path class="ln" d="M120 31L120 48" marker-end="url(#ahs)"/><rect class="f2 s-ink sw1" x="68" y="48" width="104" height="26"/><text class="tl" x="120" y="65" text-anchor="middle">Set up pins</text><path class="ln" d="M120 74L120 106" marker-end="url(#ahs)"/><path class="f2 s-ink sw1" d="M74 106L184 106 166 132 56 132Z"/><text class="tl" x="120" y="123" text-anchor="middle">Read button</text><path class="ln" d="M120 132L120 158" marker-end="url(#ahs)"/><path class="f1 s-ink sw1" d="M62 184L120 158 178 184 120 210Z"/><text class="tl" x="120" y="188" text-anchor="middle">Pressed?</text><path class="ln" d="M120 210L120 252" marker-end="url(#ahs)"/><text class="tl" x="129" y="232">Yes</text><path class="f2 s-ink sw1" d="M89 252L169 252 151 278 71 278Z"/><text class="tl" x="120" y="269" text-anchor="middle">LED on</text><path class="ln" d="M178 184L236 184"/><path class="ln" d="M236 184L236 252" marker-end="url(#ahs)"/><text class="tl" x="207" y="176" text-anchor="middle">No</text><path class="f2 s-ink sw1" d="M205 252L285 252 267 278 187 278Z"/><text class="tl" x="236" y="269" text-anchor="middle">LED off</text><path class="ln" d="M120 278L120 302"/><path class="ln" d="M236 278L236 302"/><path class="ln" d="M236 302L26 302"/><path class="ln" d="M26 302L26 90"/><path class="ln" d="M26 90L117 90" marker-end="url(#ahs)"/></svg><figcaption>The flowchart for “LED on while the button is pressed”. The loop returns to reading the button, so a change is noticed on the next pass.</figcaption></figure>
:::

Follow the arrows round the loop once. The program reads the button, decides, acts, and goes back to **read again**. A flowchart whose loop returns to the decision instead of the input never notices a new press. That is one of the most common errors.

A **trace table** follows a program by hand, one step at a time, writing down the input, the decision and the output. Here the button is released, then pressed, then released.

| Pass | Button | Pressed? | LED |
|---|---|---|---|
| 1 | released | No | off |
| 2 | pressed | Yes | on |
| 3 | pressed | Yes | on |
| 4 | released | No | off |

Try it in the widget below. Choose the button program, press the button, and use **Step** to move one box at a time. Then press **Swap Yes and No** and step again to see a bug appear.

:::html
<div class="widget" data-w="eng-flowchart" data-program="button-led"></div>
:::

You should have seen the trace table gain one row per box, and, with the answers swapped, an LED that lights exactly when you are **not** pressing. The robot and counter programs have a threshold you can edit.

## Three languages, one task

The same algorithm can be written in a high-level language such as C, where one line does a lot, or in **assembler**, where each line is one machine instruction. You will write the button task both ways.

### Arduino C

An Arduino program (a **sketch**) has two functions. `setup()` runs once after reset. `loop()` then runs again and again, for ever.

```
const int BUTTON = 2;   // pin with button
const int LED = 13;     // pin with LED

void setup() {
  pinMode(BUTTON, INPUT_PULLUP);
  pinMode(LED, OUTPUT);
}

void loop() {
  if (digitalRead(BUTTON) == LOW) {
    digitalWrite(LED, HIGH);   // pressed
  } else {
    digitalWrite(LED, LOW);    // released
  }
}
```

The words to know:

- `const int BUTTON = 2;` names a pin number, so the number appears only once.
- `pinMode(pin, mode)` sets a pin as `INPUT`, `INPUT_PULLUP` (input with the built-in pull-up on) or `OUTPUT`.
- `digitalRead(pin)` returns `HIGH` or `LOW`. `digitalWrite(pin, value)` sets an output.
- `if (…) { … } else { … }` chooses one of two blocks. `//` starts a comment.
- `int` is a whole-number variable: a named store for a whole number.
- `void` before a function name means that the function returns no value.
- Each statement (one instruction) ends with a semicolon. Braces `{ }` group the lines that belong together.

The trace matches the flowchart, with the pin values shown:

| Pass | `digitalRead(BUTTON)` | `== LOW`? | LED pin |
|---|---|---|---|
| 1 | HIGH | false | LOW |
| 2 | LOW | true | HIGH |
| 3 | HIGH | false | LOW |

:::warn One equals sign or two?
`=` **stores** a value. `==` **compares** two values. `if (x = LOW)` puts `LOW` into `x`, then tests the result, which is 0, so the block never runs. It compiles without an error. Read every condition and check for two equals signs.
:::

### PIC assembler

[Assembly language](#cs.assembly) works directly on the chip's **registers**, which are one-byte memory locations. A PIC has a special register called **W**, the working register, that most values pass through.

:::def Instruction
A single operation that the processor can carry out, such as setting one bit or jumping to another line. Assembler gives each a short name, its **mnemonic**.
:::

A **bit** is numbered from 0 (rightmost) to 7. Each port has two registers: `PORTB` holds the pin values, and `TRISB` sets the direction of each pin.

:::key TRIS: the direction register
A bit of TRIS set to **1** makes that pin an **input**; set to **0** makes it an **output**. (1 looks like I for input; 0 like O for output.)
:::

These ten instructions are enough for this chapter.

| Instruction | What it does |
|---|---|
| `movlw k` | put the number k into W |
| `movwf f` | copy W into register f |
| `bsf f, b` | set bit b of register f to 1 |
| `bcf f, b` | clear bit b of register f to 0 |
| `btfsc f, b` | test bit b; skip the next line if it is 0 |
| `btfss f, b` | test bit b; skip the next line if it is 1 |
| `decfsz f, d` | subtract 1 from f; skip the next line if the result is 0 |
| `goto label` | jump to a line |
| `call label` | jump to a subroutine, remembering where you came from |
| `return` | go back to just after the `call` |

The names spell out their meaning: **b**it **t**est **f**ile, **s**kip if **c**lear; **dec**rement **f**ile, **s**kip if **z**ero. A "file" is the PIC word for a register. In `decfsz f, d`, the `d` says where the result goes: `f` (back into the register, as in `decfsz count, f`) or `w` (into W).

Put the button on pin RB0 (bit 0 of port B) with a 10 kΩ pull-up, and the LED on RB1.

```
setup   bsf    STATUS, RP0  ; bank 1
        movlw  b'00000001'
        movwf  TRISB        ; RB0 in
        bcf    STATUS, RP0  ; bank 0
loop    btfsc  PORTB, 0     ; skip if 0
        goto   off          ; 1: released
        bsf    PORTB, 1     ; LED on
        goto   loop
off     bcf    PORTB, 1     ; LED off
        goto   loop
```

The word at the start of a line (`setup`, `loop`, `off`) is a **label**: a name for that line, which `goto` jumps to. A `;` starts a comment.

The first four lines need a word. The PIC's registers sit in **banks**. `TRISB` is in bank 1, so you set bit `RP0` of the `STATUS` register to reach it, then clear it to return to `PORTB` in bank 0. `b'00000001'` is a number written in binary; `d'250'` is decimal and `0x0A` hexadecimal.

Trace two passes, one released and one pressed. Watch which lines are skipped.

| Line run | RB0 | RB1 (LED) |
|---|---|---|
| `btfsc PORTB, 0` | 1, no skip | 0 |
| `goto off` | 1 | 0 |
| `bcf PORTB, 1` | 1 | 0 |
| `goto loop` | 1 | 0 |
| `btfsc PORTB, 0` | 0, **skip** | 0 |
| `bsf PORTB, 1` | 0 | 1 |
| `goto loop` | 0 | 1 |

:::warn TRIS the wrong way round
Writing `b'11111110'` to TRISB here would make RB0 an output and RB1 an input. The LED would never light, and pressing the button would connect an output pin driving HIGH straight to 0 V. Check TRIS against the circuit, bit by bit, before you switch on.
:::

### Which language?

C is quicker to write and read, and the same code can move to another chip. Assembler shows exactly what the chip does and exactly how long it takes, which is why it is still used for very small chips and for tight timing. Most engineers write C and read assembler when something behaves strangely.

## The tools: IDE and prototyping platforms

:::def Integrated development environment (IDE)
A program that gathers the tools for writing software in one place: an editor, a compiler, an uploader and aids for finding faults.
:::

An **electronic prototyping platform** is a ready-made microcontroller board with its software, on which you can try an idea quickly. An **Arduino Uno** board with the **Arduino IDE** is the best-known example; the micro:bit is another. You use the tools in order.

:::steps
1. **Write** the sketch in the editor.
2. **Compile** it (in the Arduino IDE, "Verify"): the compiler turns your C into machine code and reports mistakes such as a missing semicolon.
3. **Upload** it to the chip on the board, over a USB cable.
4. **Debug** it: find and fix faults by watching what the program does. Printing values to the **serial monitor** (a window on the computer that shows what the board sends back) is the simplest way; some boards also let you pause the program and step through it line by line.
:::

Before you build anything, a **simulator** such as Tinkercad Circuits lets you draw the circuit, run the code and watch the LEDs and readings on screen. A wrong connection costs nothing there. A simulator is not the real board, though: electrical noise, weak batteries, loose wires and switch bounce (see "Debouncing" below) may not show up, so test on hardware too.

## Analogue inputs, functions and loops

A temperature, a light level or a knob position is a voltage that can take any value. `analogRead(pin)` measures it.

:::key Reading a 10-bit ADC (5 V reference)
`analogRead` returns a whole number from **0 to 1023** for 0 to 5 V.
\[\text{resolution} = \frac{5\,\mathrm{V}}{2^{10}} = 4.88\,\mathrm{mV} \qquad V \approx \text{reading} \times \frac{5}{1024}\]
Each step of the reading is one resolution step. A single reading takes about 100 μs.
:::

:::eg A temperature sensor's data sheet gives 10 mV per °C, with 0 V at 0 °C. It is on pin A0. A fan on pin 9 (through a transistor) should run above 30 °C. Find the reading that marks 30 °C, and write the sketch.
**Voltage at 30 °C.** \(30 \times 10\,\mathrm{mV} = 300\,\mathrm{mV}\) [B1]

**Reading.** \(300/4.883 = 61.4\), so readings of 62 and above mean more than 30 °C. [M1] [A1]

```
const int SENSOR = A0;
const int FAN = 9;

float readTempC() {
  int reading = analogRead(SENSOR);
  float volts = reading * 5.0 / 1024;
  return volts / 0.010;   // 10 mV per °C
}

void setup() {
  pinMode(FAN, OUTPUT);
}

void loop() {
  if (readTempC() > 30.0) {
    digitalWrite(FAN, HIGH);
  } else {
    digitalWrite(FAN, LOW);
  }
}
```

`readTempC` is a **function**: a named block that returns a value. It keeps the sensor arithmetic in one place, so changing the sensor changes four lines, not the whole program. `float` is a variable that can hold a fraction.

**Trace.** A reading of 51 is 24.9 °C: fan off. A reading of 61 is 29.8 °C: off. A reading of 62 is 30.3 °C: on. [B1]

**Check.** The resolution is \(4.88/10 = 0.49\) °C. That is fine for a fan; it would not do for a clinical thermometer.

**Decide.** Near 30 °C the fan may switch on and off many times a second as the reading flickers between 61 and 62. You will fix this with **hysteresis** (two thresholds) in [Control systems and feedback](#eng.control).
:::

:::warn Integer division and overflow
In C, dividing one whole number by another throws away the remainder. `analogRead(A0) / 1023 * 5` is **0** for every reading below 1023, because `reading / 1023` is done first. Write `reading * 5.0 / 1024`: the `5.0` makes the arithmetic use fractions. Also, an `int` on the Uno holds only −32 768 to 32 767, so `reading * 5000 / 1024` overflows. Write `5000L` to use a longer number.
:::

A loop repeats a block. A `for` loop repeats a known number of times. This function flashes an LED `n` times:

```
void blink(int n) {
  for (int i = 0; i < n; i++) {
    digitalWrite(13, HIGH);
    delay(200);          // wait 200 ms
    digitalWrite(13, LOW);
    delay(200);
  }
}
```

The brackets after `for` hold three parts, separated by semicolons:

- the start value, `int i = 0`, run once;
- the condition, `i < n`, tested before each pass;
- the step, `i++`, done after each pass. `i++` adds 1 to `i`.

Its trace for `blink(3)`:

| Pass | `i` | `i < 3`? | LED action |
|---|---|---|---|
| 1 | 0 | yes | on 0.2 s, off 0.2 s |
| 2 | 1 | yes | on 0.2 s, off 0.2 s |
| 3 | 2 | yes | on 0.2 s, off 0.2 s |
| end | 3 | no | loop finishes |

## Timing without blocking

### Pulse width modulation

A pin can only be fully on or fully off. To dim a lamp or slow a motor, switch it on and off so fast that the load responds to the average, as in [Transformers, motors and generators](#eng.motors).

:::def Duty cycle
The fraction of each period of a pulse train for which the signal is high.
:::

`analogWrite(pin, value)` makes this signal on certain pins. The value runs from **0 to 255** and sets the duty cycle to value/255. On the Uno the frequency is about 490 Hz on most such pins (980 Hz on pins 5 and 6). The average voltage is \(5 \times\) duty.

:::html
<figure class="fig small"><svg viewBox="0 0 340 268" role="img" aria-label="Three square waves of the same period T between 0 and 5 volts, each shown for two periods. Duty cycle 25 percent, average 1.25 volts. Duty cycle 50 percent, average 2.5 volts. Duty cycle 75 percent, average 3.75 volts."><text class="tl" x="46" y="22">duty 25%, average 1.25 V</text><path class="ax" d="M46 70.1L314 70.1"/><path class="ln-m thin dash" d="M46 61L306 61"/><path class="c1 sw2" d="M46 70L46 34 78.5 34 78.5 70 176 70 176 34 208.5 34 208.5 70 306 70"/><text class="ts" x="36" y="39" text-anchor="end">5 V</text><text class="ts" x="36" y="74" text-anchor="end">0</text><text class="tl" x="46" y="102">duty 50%, average 2.5 V</text><path class="ax" d="M46 150.1L314 150.1"/><path class="ln-m thin dash" d="M46 132L306 132"/><path class="c1 sw2" d="M46 150L46 114 111 114 111 150 176 150 176 114 241 114 241 150 306 150"/><text class="ts" x="36" y="119" text-anchor="end">5 V</text><text class="ts" x="36" y="154" text-anchor="end">0</text><text class="tl" x="46" y="182">duty 75%, average 3.75 V</text><path class="ax" d="M46 230.1L314 230.1"/><path class="ln-m thin dash" d="M46 203L306 203"/><path class="c1 sw2" d="M46 230L46 194 143.5 194 143.5 230 176 230 176 194 273.5 194 273.5 230 306 230"/><text class="ts" x="36" y="199" text-anchor="end">5 V</text><text class="ts" x="36" y="234" text-anchor="end">0</text><path class="ln-m thin" d="M46 258L176 258"/><path class="ln-m thin" d="M46 253L46 263"/><path class="ln-m thin" d="M176 253L176 263"/><text class="ts" x="186" y="262">one period, T</text></svg><figcaption>Three duty cycles from the same 5 V pin. The pin is only ever at 0 V or 5 V; the fraction of each period spent high sets the average.</figcaption></figure>
:::

A knob can set the brightness. The ADC gives 0 to 1023 and `analogWrite` wants 0 to 255, so divide by 4:

```
void loop() {
  int knob = analogRead(A0);  // 0 to 1023
  analogWrite(9, knob / 4);   // 0 to 255
}
```

| Pass | `knob` | `knob / 4` | Duty | Average |
|---|---|---|---|---|
| 1 | 0 | 0 | 0% | 0 V |
| 2 | 600 | 150 | 58.8% | 2.94 V |
| 3 | 1023 | 255 | 100% | 5 V |

Here integer division is exactly what you want: 1023/4 gives 255, the largest value allowed.

### delay() blocks everything

`delay(200)` makes the processor wait and do nothing else. For `blink` that is harmless. In a machine it is not: during `delay(5000)` a pressed stop button is simply not read for five seconds.

The answer is to **look at the clock** instead of waiting. `millis()` returns the number of milliseconds since the sketch started. Remember when you last did something, and do it again when enough time has passed.

```
const unsigned long HALF = 500;  // ms
unsigned long last = 0;
bool ledOn = false;

void setup() {
  pinMode(13, OUTPUT);
}

void loop() {
  unsigned long now = millis();
  if (now - last >= HALF) {
    last = now;
    ledOn = !ledOn;          // flip
    digitalWrite(13, ledOn);
  }
  // other jobs run here, every pass
}
```

`unsigned long` is a whole number that cannot be negative, up to about 4.29 thousand million. `bool` holds `true` or `false`, and `!` means "not". The LED flashes, and the rest of the loop still runs thousands of times a second.

| `millis()` | `now - last` | ≥ 500? | LED | `last` |
|---|---|---|---|---|
| 0 | 0 | no | off | 0 |
| 300 | 300 | no | off | 0 |
| 500 | 500 | yes | on | 500 |
| 800 | 300 | no | on | 500 |
| 1000 | 500 | yes | off | 1000 |

:::exam Explaining why delay() is a problem
Say what cannot happen while the program waits: "inputs are not read and no other output can change during the delay". Then give the cure: record the time with `millis()` and test whether the interval has passed, so the loop keeps running.
:::

### Debouncing

Press a real switch and its metal contacts bounce apart several times before they settle. A fast processor sees one press as several.

:::def Contact bounce
The rapid making and breaking of a switch contact for a few milliseconds after it is operated, giving several pulses instead of one.
:::

You can cure it with a resistor, capacitor and Schmitt trigger, as in [Op-amps and filters](#eng.opamps). Or cure it in software: accept a new state only when the pin has **stayed** the same for about 20 ms.

```
const unsigned long WAIT = 20;  // ms
int stable = HIGH;       // accepted state
int lastRaw = HIGH;      // last reading
unsigned long changed = 0;
int presses = 0;

void setup() {
  pinMode(2, INPUT_PULLUP);
}

void loop() {
  int raw = digitalRead(2);
  if (raw != lastRaw) {      // it moved
    changed = millis();
    lastRaw = raw;
  }
  if (millis() - changed >= WAIT
      && raw != stable) {
    stable = raw;            // settled
    if (stable == LOW) presses++;
  }
}
```

`&&` means "and", `||` means "or", `!=` means "is not equal to", and `presses++` adds 1. Here is a press at 10 ms that bounces once:

| Time/ms | `raw` | `changed` | `stable` | `presses` |
|---|---|---|---|---|
| 0 | HIGH | 0 | HIGH | 0 |
| 10 | LOW | 10 | HIGH | 0 |
| 12 | HIGH | 12 | HIGH | 0 |
| 13 | LOW | 13 | HIGH | 0 |
| 32 | LOW | 13 | HIGH | 0 |
| 33 | LOW | 13 | LOW | 1 |

The bounce at 12 ms restarted the timing, and only at 33 ms, 20 ms after the last change, was the press accepted. Releasing the button is debounced by the same lines.

## Interrupts and polling

The debounce code asks "what is the button doing now?" on every pass. That is **polling**.

:::def Polling
Checking an input repeatedly, at times chosen by the program, to see whether it has changed.
:::

:::def Interrupt
A signal from hardware that makes the processor stop what it is doing, run a short special routine, and then carry on where it left off.
:::

:::def Interrupt service routine (ISR)
The short block of code that runs when an interrupt happens.
:::

:::analogy
Polling is getting up every minute to see if anyone is at the door. An interrupt is a doorbell: you carry on reading until it rings, deal with the visitor, then find your page again.
:::

:::steps
1. **Flag.** The hardware notices the event and sets a flag bit.
2. **Save.** The processor finishes its current instruction and saves where it was.
3. **Service.** The interrupt service routine runs.
4. **Clear the flag**, so the same event is not serviced again.
5. **Return** to the saved place.
:::

On the Arduino, pins 2 and 3 can raise external interrupts. The ATmega clears the flag itself when the routine starts. This sketch counts pulses from a wheel sensor:

```
volatile unsigned long pulses = 0;

void countPulse() {      // the ISR
  pulses++;
}

void setup() {
  pinMode(2, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(2),
                  countPulse, FALLING);
}

void loop() {
  noInterrupts();
  unsigned long copy = pulses;
  interrupts();
  showOnScreen(copy);    // slow: 30 ms
}
```

`showOnScreen` stands for your own display function. `FALLING` means "when the pin goes from HIGH to LOW". `volatile` tells the compiler that the variable can change at any moment, so it must read it from memory every time. `noInterrupts()` and `interrupts()` stop the count changing halfway through copying its four bytes. Keep an ISR very short: no delays and no slow printing, because other work waits until it ends.

| Event | `pulses` | `copy` shown |
|---|---|---|
| screen update starts | 0 | 0 |
| pin falls (ISR runs) | 1 | 0 |
| pin falls again (ISR runs) | 2 | 0 |
| next pass of `loop` | 2 | 2 |

:::eg The wheel sensor gives a LOW pulse 2 ms long every 8 ms (125 pulses a second). The loop takes 30 ms because of the screen. Compare polling with the interrupt.
**Polling.** The pin is read once every 30 ms, about 33 times a second. [M1] It is LOW for only a quarter of the time, so roughly a quarter of the readings catch a pulse: about 8 counts a second instead of 125. [A1]

**Interrupt.** Every falling edge sets the flag, so all 125 pulses are counted. [B1] If the routine takes 5 μs, it uses \(125 \times 5\,\mathrm{\mu s} = 0.63\,\mathrm{ms}\) each second, under 0.1% of the time. [B1]

**Decision.** Use the interrupt. Polling is only safe when the loop time is shorter than the shortest pulse (here under 2 ms) on every single pass.
:::

On a PIC you set up the interrupt and clear the flag yourself. The **INTCON** register holds the control bits: `GIE` enables interrupts in general, `INTE` enables the one on pin RB0, and `INTF` is its flag (some data sheets call these two `INT0IE` and `INT0IF`). When an interrupt happens the PIC jumps to address 0x04. This program latches an alarm LED on RB1 when RB0 falls:

```
        org    0x00
        goto   setup
        org    0x04         ; interrupt
isr     bsf    PORTB, 1     ; alarm on
        bcf    INTCON, INTF ; clear flag
        retfie              ; return
setup   bsf    STATUS, RP0  ; bank 1
        movlw  b'00000001'
        movwf  TRISB
        bcf    OPTION_REG, INTEDG
        bcf    STATUS, RP0  ; bank 0
        bcf    PORTB, 1
        bsf    INTCON, INTE ; RB0 int
        bsf    INTCON, GIE  ; all on
main    goto   main         ; wait
```

`org` tells the assembler where in memory to put the next line. `OPTION_REG` is another settings register, in bank 1. Clearing its `INTEDG` bit chooses the falling edge. `retfie` returns and switches interrupts back on (they are off while the routine runs).

| Step | RB0 | `INTF` | RB1 | What runs |
|---|---|---|---|---|
| waiting | 1 | 0 | 0 | `main` |
| pressed | 0 | 1 | 0 | jump to 0x04 |
| service | 0 | 1 | 1 | `bsf PORTB, 1` |
| clear | 0 | 0 | 1 | `bcf INTCON, INTF` |
| return | 0 | 0 | 1 | `main` |

:::warn Forgetting to clear the flag
If `INTF` stays set, the PIC jumps straight back into the routine after `retfie`, for ever, and the main program never runs again. The alarm looks right, but nothing else works.
:::

This routine only uses `bsf` and `bcf`, which change neither W nor the STATUS register. A routine that does more must first copy W (and STATUS) to spare registers and restore them before `retfie`, or the main program resumes with wrong values.

## Delay loops and timers

A PIC has no `delay()`. You make one by counting down.

```
delay   movlw  d'250'       ; 1 cycle
        movwf  count        ; 1 cycle
d1      decfsz count, f     ; 1 (2 if skip)
        goto   d1           ; 2 cycles
        return              ; 2 cycles
```

`decfsz count, f` takes 1 from `count`, stores it back in `count`, and skips the `goto` when the result is zero. With `count = 3` the trace is:

| Line | `count` after | Cycles |
|---|---|---|
| `decfsz` | 2 | 1 |
| `goto d1` | 2 | 2 |
| `decfsz` | 1 | 1 |
| `goto d1` | 1 | 2 |
| `decfsz` (skips) | 0 | 2 |

:::formula Time of a single delay loop
For \(N\) passes (1 to 255), including the 2 cycles of the `call` that started it:
\[\text{cycles} = 3N + 5 \qquad \text{time} = (3N + 5)\,T_{cy}\]
\(T_{cy}\) is the instruction cycle, 1 μs at 4 MHz.
:::

:::proof Where 3N + 5 comes from
`call` 2 cycles, `movlw` 1, `movwf` 1. The loop runs `decfsz` and `goto` together \(N - 1\) times, at 3 cycles each: \(3(N - 1)\). The last `decfsz` skips the `goto` and takes 2. `return` takes 2.
Total \(= 2 + 1 + 1 + 3(N - 1) + 2 + 2 = 3N + 5\).
:::

So \(N = 250\) gives \(755\,\mathrm{\mu s}\). The largest single loop is under 1 ms. For longer delays, put one loop inside another:

```
delay   movlw  d'200'
        movwf  outer
d2      movlw  d'249'
        movwf  inner
d1      decfsz inner, f
        goto   d1
        decfsz outer, f
        goto   d2
        return
```

:::eg Find the time taken by this nested delay at 4 MHz, including the call.
**Inner part.** Each pass of the outer loop loads `inner` (2 cycles) and counts it down (\(3 \times 249 - 1 = 746\) cycles): 748 cycles. [M1]

**Outer part.** 199 passes take \(748 + 3 = 751\) cycles (with `decfsz outer` and `goto d2`); the last takes \(748 + 2 = 750\). [M1]

**Total.** \(199 \times 751 + 750 = 150\,199\), then add `call` (2), `movlw` and `movwf` for `outer` (2), and `return` (2): **150 205 cycles** [A1]
\(= 0.150\,\mathrm{s}\) [A1]

**Check.** Roughly \(200 \times 250 \times 3 = 150\,000\). It agrees.
:::

A better way on any chip is to use a **timer**. The PIC's 8-bit Timer0 can count one step for every 256 instruction cycles (a **prescaler** of 1:256). It then overflows every \(256 \times 256 \times 1\,\mathrm{\mu s} = 65.5\,\mathrm{ms}\), sets a flag and can raise an interrupt. The processor is free in the meantime, which is exactly what `millis()` relies on.

## State machines

Many machines are best described as a set of **states**, with rules for moving between them.

:::def State machine
A design in which the system is always in exactly one of a small number of states, and moves to another state (a **transition**) only when a stated event happens.
:::

A lift door is a good example. It can be CLOSED, OPENING, OPENED or CLOSING. Two limit switches report when it is fully open or fully shut, and a light beam across the doorway reports an obstruction.

:::html
<figure class="fig small"><svg viewBox="0 0 340 250" role="img" aria-label="State diagram with four states. CLOSED goes to OPENING on a call. OPENING goes to OPENED when the open switch is hit. OPENED goes to CLOSING after 5 seconds. CLOSING goes to CLOSED when the shut switch is hit, and back to OPENING if the doorway beam is broken. A start arrow enters CLOSING."><rect class="f1 s-ink sw1" x="17" y="33" width="90" height="34" rx="10"/><text class="tl" x="62" y="54" text-anchor="middle">CLOSED</text><rect class="f1 s-ink sw1" x="233" y="33" width="90" height="34" rx="10"/><text class="tl" x="278" y="54" text-anchor="middle">OPENING</text><rect class="f1 s-ink sw1" x="233" y="173" width="90" height="34" rx="10"/><text class="tl" x="278" y="194" text-anchor="middle">OPENED</text><rect class="f1 s-ink sw1" x="17" y="173" width="90" height="34" rx="10"/><text class="tl" x="62" y="194" text-anchor="middle">CLOSING</text><path class="ln" d="M109 50L229 50" marker-end="url(#ahs)"/><text class="tl" x="169" y="40" text-anchor="middle">call</text><path class="ln" d="M278 69L278 169" marker-end="url(#ahs)"/><text class="tl" x="270" y="116" text-anchor="end">open</text><text class="tl" x="270" y="132" text-anchor="end">switch</text><path class="ln" d="M231 190L111 190" marker-end="url(#ahs)"/><text class="tl" x="171" y="208" text-anchor="middle">after 5 s</text><path class="ln" d="M62 171L62 71" marker-end="url(#ahs)"/><text class="tl" x="54" y="116" text-anchor="end">shut</text><text class="tl" x="54" y="132" text-anchor="end">switch</text><path class="ln" d="M92 171L244 70" marker-end="url(#ahs)"/><text class="tl" x="128" y="108" text-anchor="middle">beam broken</text><circle class="fi" cx="62" cy="236" r="4"/><path class="ln" d="M62 236L62 210" marker-end="url(#ahs)"/><text class="tl" x="74" y="240">start</text></svg><figcaption>State diagram for an automatic lift door. Each arrow is a transition, labelled with the event that causes it. The program starts in CLOSING, which is safe whatever position the door is in.</figcaption></figure>
:::

The same design as a **transition table**, which is easier to check for gaps:

| State | Motor | Event | Next state |
|---|---|---|---|
| CLOSED | stop | call button | OPENING |
| OPENING | open | open switch | OPENED |
| OPENED | stop | 5 s passed | CLOSING |
| CLOSING | close | beam broken | OPENING |
| CLOSING | close | shut switch | CLOSED |

In C, a `switch` chooses the block for the current state:

```
enum State {CLOSED, OPENING,
            OPENED, CLOSING};
State state = CLOSING;   // safe start
unsigned long since = 0;

void loop() {
  switch (state) {
  case CLOSED:
    motor(0);
    if (on(CALL)) state = OPENING;
    break;
  case OPENING:
    motor(1);
    if (on(OPEN_SW)) {
      since = millis();
      state = OPENED;
    }
    break;
  case OPENED:
    motor(0);
    if (millis() - since >= 5000)
      state = CLOSING;
    break;
  case CLOSING:
    motor(-1);
    if (on(BEAM)) state = OPENING;
    else if (on(SHUT_SW))
      state = CLOSED;
    break;
  }
}
```

`enum` gives the states names, and `CALL`, `OPEN_SW`, `SHUT_SW` and `BEAM` are pin numbers. `on(pin)` and `motor(direction)` are functions you would write: one reports whether a sensor is active, the other drives the motor forwards (1), backwards (−1) or not at all (0). The program never waits, so the beam is checked on every pass.

:::warn Forgetting break
Without `break`, C carries on into the next `case`. Delete the `break` after CLOSED and the same pass would also run the OPENING block, so the motor would be told to open while the state is still CLOSED.
:::

A state machine is **tested with a table of cases**: put it in a state, give an event, and check the next state. Include the awkward cases, not just the normal journey.

| Case | State | Event | Expected next |
|---|---|---|---|
| 1 | CLOSED | call | OPENING |
| 2 | OPENING | open switch | OPENED |
| 3 | OPENED | 4.9 s passed | OPENED |
| 4 | OPENED | 5.0 s passed | CLOSING |
| 5 | CLOSING | beam broken | OPENING |
| 6 | CLOSING | beam and shut switch | OPENING |
| 7 | CLOSED | beam broken | CLOSED |

Case 6 shows why the order of the two tests matters: the beam is tested first, so a person in the doorway wins over the shut switch.

## Embedded devices: networks, security and safety

An **embedded system** is a computer built into a product to do one job. Many now talk to each other: a thermostat to a phone, a sensor in a field to a farm office, the parts of a car to each other.

### How they connect

- **Wired serial buses** join chips and modules in one product. Cars use a two-wire bus called **CAN** to link their controllers.
- **Wi-Fi** reaches the internet through a router, with high data rates and fairly high power use.
- **Bluetooth Low Energy** covers a few metres on very little power, so a coin cell can last months.
- A **publish and subscribe** system, such as **MQTT**, lets each device send messages to a named topic on a central server (a **broker**). Any device that has subscribed to the topic receives them. The sensor need not know who is listening.

### Keeping them secure

A device on a network can be attacked. In 2016 the **Mirai** malware took over large numbers of internet-connected cameras and recorders by trying a short list of factory user names and passwords, then used them to flood a major internet service with traffic. Since 29 April 2024, UK law has banned universal default passwords on consumer connectable products. Makers must also publish a way to report security problems and say how long security updates will be provided.

:::key Securing an embedded device
- No shared default password: each unit has its own, or the user must set one at first use.
- Encrypt data and check who is connecting, as in [Security, privacy and data integrity](#cs.security).
- Provide software updates, and check that an update is genuine before installing it.
- Switch off services and ports that are not needed.
- Never let a network message alone switch off a safety function.
:::

### Failing safely

A program can crash or hang. A good design expects it.

:::def Watchdog timer
A hardware timer that resets the microcontroller unless the program restarts it regularly. If the program hangs, the restarting stops and the reset brings it back.
:::

On the Arduino, `wdt_enable(WDTO_1S)` (from `avr/wdt.h`) starts a one-second watchdog and `wdt_reset()` restarts its count. A PIC uses the instruction `clrwdt`. Put the restart at **one** place in the main loop, so that it happens only if the whole loop is running.

:::eg A conveyor controller's loop normally takes at most 120 ms, but a sensor read can sometimes add 300 ms. The motor must be stopped within 1.5 s if the program hangs. The watchdog offers 0.25 s, 0.5 s, 1 s, 2 s. Choose.
**Longest healthy loop:** \(120 + 300 = 420\,\mathrm{ms}\). The timeout must be well above this, or the watchdog will reset a working program. [B1]

**Latest safe stop:** 1.5 s, so 2 s is too slow. [B1]

**Choose 1 s.** [B1] It is 2.4 times the worst healthy loop and inside the 1.5 s limit. 0.5 s would leave only 80 ms of margin.

**Also:** after reset the outputs must start OFF, and the program must not restart the belt without a fresh start command. [B1]
:::

:::key Safe design rules
- **Safe start state.** After any reset, outputs are off or moving towards safety.
- **Fail safe.** A broken wire or lost sensor should look like danger, not like "all clear".
- **Independent protection.** A hazard that can injure needs a hardware limit (an interlock or cut-out) that works even if the software is wrong.
- **Watchdog** to recover from a hang.
:::

:::story Therac-25: when software was the only guard
The Therac-25 was a radiotherapy machine. Between 1985 and 1987 it gave six known massive overdoses of radiation. Investigators Nancy Leveson and Clark Turner found that one cause was a **race condition** in the software: the outcome depended on how fast the operator typed, so it was hard to reproduce. An earlier model had hardware interlocks that stopped the beam in unsafe set-ups; on the Therac-25 they had been removed and the software was trusted alone. The lesson is that software errors are not rare accidents. A hazard needs protection that does not depend on the code being right.
:::

:::board
Eduqas A Level Electronics prints the PIC16F88 pinout, instruction list, number notation and the INTCON and STATUS registers in its Data Booklet, so you need to **use** the instructions rather than remember them.
:::

:::eg Spot the error: a sketch reads a 5 V sensor on A0. Find the voltage it reports when the reading is 700.
A student wrote this.

Line 1: the ADC is 10 bit, so one step is \(5/1024 = 4.88\,\mathrm{mV}\)

Line 2: the code is `float v = reading / 1024 * 5.0;`

Line 3: so for a reading of 700 the sketch reports \(v = 3.42\,\mathrm{V}\)

Line 1 is correct [B1]. **Line 2 is wrong:** `reading / 1024` is integer division, done first, and gives 0, so `v` is 0.0 for every reading. It earns [M0], and so line 3 earns [A0]: the code reports 0 V, not 3.42 V.

Correct code: `float v = reading * 5.0 / 1024;` [M1]

which gives \(700 \times 5.0/1024 = 3.42\,\mathrm{V}\) [A1]
:::

:::try Practice
Q: For each item, say which memory should hold it: (a) the program, (b) a running total of items counted, (c) a user's chosen alarm temperature that must survive a power cut.
A: (a) flash. (b) SRAM. (c) EEPROM.
Q: A car's courtesy light should be on while any door is open. List the inputs, output and process, with two door switches that read LOW when the door is open.
A: Inputs: two door switches with pull-ups. Output: lamp through a transistor. Process: read both; if either is LOW turn the lamp on, otherwise off; repeat.
Q: A board uses a 10-bit ADC with a 3.3 V reference. Find the voltage for a reading of 400.
A: \(400 \times 3.3/1024 = 1.29\,\mathrm{V}\).
Q: What value should `analogWrite` be given for a duty cycle of 40% on a 5 V pin, and what is the average voltage?
A: \(0.40 \times 255 = 102\). Average \(= 0.40 \times 5 = 2.0\,\mathrm{V}\).
Q: The lines `btfss PORTB, 2` then `goto alarm` follow each other. When does the program go to `alarm`?
A: `btfss` skips the `goto` when the bit is 1. So it goes to `alarm` when RB2 is **0**.
Q: Find the time of the single delay loop with \(N = 100\) at 4 MHz, including the call.
A: \(3 \times 100 + 5 = 305\) cycles, so 305 μs.
Q: A kettle has states IDLE, HEATING and DONE, a start button and a boil sensor. It returns to IDLE when lifted off its base. Write its transition table.
A: IDLE and start pressed → HEATING (element on). HEATING and boil sensor → DONE (element off). HEATING and lifted → IDLE. DONE and lifted → IDLE. The element is on only in HEATING.
Q: A loop takes 12 ms. Can it reliably poll a pulse 4 ms long? Give a fix.
A: No: a pulse can start and end between two readings. Use an interrupt, or make the loop shorter than 4 ms on every pass.
Q: A heating thermostat sends its readings over Wi-Fi and can be set from a phone. Give two security measures and one safety measure that its designer should include.
A: Security, any two: a password unique to each unit or set by the user; encrypted messages and a check on who is connecting; updates that are verified before they are installed; unused services switched off. Safety: a separate high-temperature cut-out in hardware, so that no network message or software fault can overheat the house.
:::

:::try Exam practice ★ to ★★★
Q: [3 marks] ★ State what is meant by an interrupt, and give one advantage and one disadvantage compared with polling.
A: A hardware signal that makes the processor suspend the program, run a service routine and then return. [B1] Advantage: short or urgent events are not missed while the program is busy. [B1] Disadvantage: harder to test, since it can happen at any moment and shared variables need protection. [B1]
Q: [4 marks] ★ A 10-bit ADC with a 5.0 V reference reads a potentiometer. (a) Calculate its resolution. (b) Calculate the reading expected for 1.80 V.
A: (a) \(5.0/1024\) [M1] \(= 4.88\,\mathrm{mV}\) [A1]
(b) \(1.80/0.004883\) [M1] \(= 368.6\), so a reading of 368 or 369 [A1]
Q: [6 marks] ★★ An LDR divider on pin A1 gives a higher reading in brighter light. Write an Arduino sketch in which a lamp on PWM pin 6 gets brighter as the room gets darker, and is completely off when the reading is above 800.
H: The reading runs 0 to 1023 and `analogWrite` wants 0 to 255. You also need to turn the direction round.
A: `pinMode(6, OUTPUT);` in `setup` [B1]
In `loop`: `int light = analogRead(A1);` [B1]
`if (light > 800) analogWrite(6, 0);` [M1] [A1]
`else analogWrite(6, 255 - light / 4);` [M1] (M1 for scaling to 0–255 and reversing)
For example a reading of 200 gives \(255 - 50 = 205\), bright; 800 gives 55, dim. [A1]
Q: [6 marks] ★★ A machine motor on RB3 must run only while the run switch on RB1 **and** the guard switch on RB2 both read 0. All three pins are on port B. Write the direction set-up and the main loop in PIC assembler.
H: Test the bits one at a time, and jump to "stop" as soon as either is 1.
A: `bsf STATUS, RP0` then `movlw b'00000110'` and `movwf TRISB`, then `bcf STATUS, RP0` [M1] [A1]
`loop  btfsc PORTB, 1` then `goto stop` [M1]
`btfsc PORTB, 2` then `goto stop` [M1]
`bsf PORTB, 3` then `goto loop` [A1]
`stop  bcf PORTB, 3` then `goto loop` [A1]
Q: [5 marks] ★★ (a) Choose \(N\) so that the single delay loop takes 0.500 ms at 4 MHz, including the call. (b) State the delay with the same \(N\) at 8 MHz.
A: (a) 0.500 ms is 500 cycles. [B1] \(3N + 5 = 500\) [M1] so \(N = 165\) [A1]
(b) Each cycle is 0.5 μs at 8 MHz [B1], so the delay is 0.250 ms [A1]
Q: [6 marks] ★★ A student will build an automatic plant waterer with an Arduino board. (a) State what an IDE is. (b) Describe the steps from writing the sketch to checking that it works. (c) Give one benefit and one limit of testing the circuit in a simulator first.
A: (a) A program that brings together an editor, compiler, uploader and tools for finding faults. [B1]
(b) Write the sketch, compile it to check for errors [B1], upload it to the board [B1], then debug by watching the serial monitor. [B1]
(c) Benefit: mistakes cost nothing and no parts are damaged. [B1] Limit: real noise, bounce or loose wires may not appear. [B1]
Q: [8 marks] ★★★ A heater controller runs `heaterOn(); delay(30000); heaterOff();` and also has an over-temperature sensor and a stop button. (a) Explain the hazard. (b) Rewrite the timing with `millis()` so both are checked continually. (c) Suggest one further protection that does not rely on software.
H: Which inputs can the program read during the 30 s?
H: Store the time when the heater was switched on, and test three conditions on every pass.
A: (a) During `delay` no input is read, [B1] so a stop press or over-temperature is ignored for up to 30 s while the heater stays on. [B1]
(b) On start: `t0 = millis(); heaterOn(); heating = true;` [M1]
In `loop`: `if (heating && (millis() - t0 >= 30000 || stopPressed() || tooHot()))` [M1] [A1] (`||` means "or")
`{ heaterOff(); heating = false; }` [A1]
(c) A thermal fuse or thermostat in the supply to the element, which opens at a fixed temperature whatever the program does. [B1] [B1]
Q: [9 marks] ★★★ A ticket machine takes £1 coins and £2 coins. A ticket costs £2. It gives the ticket, and £1 change if needed. (a) Choose states. (b) Write the transition table. (c) Give two test cases that check awkward situations.
H: The state is the money already paid: £0 or £1.
H: A £2 coin when £1 has been paid needs change.
A: (a) States PAID0 and PAID1 [B1] [B1]
(b) PAID0 + £1 → PAID1. [B1] PAID0 + £2 → ticket, PAID0. [B1] PAID1 + £1 → ticket, PAID0. [B1] PAID1 + £2 → ticket and £1 change, PAID0. [B1]
(c) Start in PAID1 and insert £2: expect a ticket, one £1 returned, PAID0. [B1] Press cancel in PAID1: the machine should return £1 and go to PAID0, so the table needs that row too. [B1] A power cut in PAID1: the amount should be stored or the coin returned. [B1]
:::

:::try Stretch for A*
Q: [6 marks] ★★★ Put a third loop, loaded with \(P\), around the nested delay. Show that with inner count \(N\), middle count \(M\) and outer count \(P\) the delay, including the call, is \(P(M(3N + 4) + 4) + 5\) cycles, and find values giving 0.500 s at 4 MHz.
H: One pass of the outer loop is: load the middle count (2 cycles), the nested loops \((M(3N + 4) - 1)\), then `decfsz` and `goto`.
H: Choose \(P = 4\), \(M = 200\) and solve for \(N\).
A: One pass of the nested loops costs \(M(3N + 4) - 1\) cycles, found as in the worked example. [M1]
Adding 2 for loading the middle counter gives \(M(3N + 4) + 1\) per outer pass. [M1]
\(P - 1\) passes add 3 (`decfsz`, `goto`) and the last adds 2, so the outer loop takes \(P(M(3N + 4) + 4) - 1\). [A1]
Adding `call`, the two loading instructions and `return` (6) gives \(P(M(3N + 4) + 4) + 5\). [A1]
With \(P = 4\), \(M = 200\): \(4(200(3N + 4) + 4) + 5 \approx 500\,000\), so \(3N + 4 \approx 625\) and \(N = 207\) [M1]
giving 500 021 cycles, \(0.500\,\mathrm{s}\) [A1]
Q: [5 marks] ★★★ `millis()` returns an `unsigned long` that returns to 0 after \(2^{32}\) ms. (a) After how many days? (b) With `last` equal to \(2^{32} - 100\), show that `now - last >= 500` still works when `now` is 400.
H: Unsigned subtraction wraps round: add \(2^{32}\) to a negative result.
A: (a) \(2^{32}/(1000 \times 86\,400)\) [M1] \(= 49.7\) days [A1]
(b) \(400 - (2^{32} - 100) = 500 - 2^{32}\), which is negative, so the unsigned result is \(500 - 2^{32} + 2^{32} = 500\) [M1] [A1]
That is exactly the true elapsed time (100 ms before the wrap and 400 ms after), so the test passes correctly. [B1] Writing `if (now >= last + 500)` would fail. The sum `last + 500` also wraps, to 400. At \(\mathrm{now} = 2^{32} - 50\), only 50 ms after `last`, the test \(\mathrm{now} \ge 400\) is already true.
:::

:::quiz Quick quiz
? Which memory keeps a user's settings through a power cut and can be rewritten by the running program?
- SRAM
+ EEPROM
- the W register
> SRAM is volatile. Flash also survives power loss, but it normally holds the program.
? A button connects an input pin to 0 V, with a pull-up resistor. What does the pin read while the button is pressed?
+ LOW
- HIGH
- it floats at random
> Pressing connects the pin to 0 V. Released, the pull-up holds it HIGH.
? What does `analogRead(A0) / 1023 * 5` give when the reading is 600?
- 2.93
- 3
+ 0
> 600/1023 is integer division, giving 0, and 0 × 5 is 0.
? Which TRIS value makes RB0 and RB1 inputs and all other port B pins outputs?
+ b'00000011'
- b'11111100'
- b'00000010'
> A 1 means input. Bits 0 and 1 are the two rightmost digits.
? After `btfsc PORTB, 3`, the next line is skipped when
- bit 3 is 1
+ bit 3 is 0
- port B is all zeros
> btfsc means bit test, skip if clear.
? Why is `delay(2000)` a poor choice in a controller with a stop button?
- it uses too much flash memory
- it changes the PWM frequency
+ the button is not read while the program waits
> The processor does nothing else during the delay.
? What must a PIC interrupt routine do before `retfie`?
+ clear the interrupt flag
- set GIE to 0
- call the main program
> Otherwise it re-enters the routine immediately. retfie itself re-enables GIE.
? A watchdog timer is useful because it
- measures how long the loop takes
- debounces switches automatically
+ resets the chip if the program stops running properly
> The healthy program restarts it regularly; a hung program does not.
:::

:::checklist What you can now do
- [ ] I can describe the CPU, clock, memories, ports, timers, ADC, serial links and reset of a microcontroller.
- [ ] I can turn a task into inputs, outputs, a flowchart and a program, and trace it.
- [ ] I can write short Arduino sketches with digital and analogue inputs and outputs, conditions, loops and functions.
- [ ] I can say what an IDE does and how to write, compile, upload, debug and simulate a program for a prototyping board.
- [ ] I can use PWM, time events with millis() and debounce a switch in software.
- [ ] I can explain interrupts, give the steps of servicing one, and compare them with polling.
- [ ] I can read and write simple PIC assembler with TRIS, bit tests, loops and delays, and calculate a delay.
- [ ] I can design a program as a state machine and test it with a table of cases.
- [ ] I can explain how embedded devices are networked and how to keep them safe and secure.
:::

## Limits of the model

- Real chips have many more registers, clock settings and fuses (settings bits programmed into the chip, not electrical fuses) than shown; a data sheet of several hundred pages is normal.
- Cycle counting assumes no interrupt arrives during the delay. An interrupt lengthens it.
- Larger systems run a **real-time operating system** that shares the processor between tasks with deadlines.
- First-year courses go on to direct register programming in C, to serial protocols in detail and to testing software systematically.

:::recap
- A microcontroller holds a CPU, clock, flash (program), SRAM (variables), EEPROM (saved settings), ports, timers, ADC and serial links on one chip.
- A pull-up holds an input HIGH; pressing a button to 0 V reads LOW. Never leave an input floating.
- IDE: write, compile, upload, debug. Simulate first, then test on real hardware.
- Arduino: `setup()` once, `loop()` for ever. `analogRead` gives 0–1023 for 0–5 V; `analogWrite` takes 0–255.
- `=` stores, `==` compares. Integer division throws away fractions.
- Time with `millis()` rather than `delay()`; accept a switch change only after it has been stable for about 20 ms.
- Interrupt: flag, save, service, clear the flag, return.
- PIC: TRIS 1 = input; btfsc skips on 0, btfss skips on 1; a single delay loop takes \(3N + 5\) cycles.
- State machines: states, events, transitions; test every row, including awkward ones.
- Safe start state, fail safe, independent hardware protection and a watchdog.
:::

:::links
- practise: [Built-in examples](https://docs.arduino.cc/built-in-examples/) · Arduino · tested sketches for buttons, debouncing, analogue input and timing without delay
- read: [Learn](https://docs.arduino.cc/learn/) · Arduino · how the boards, memories, timers and serial links work
- explore: [Tinkercad Circuits](https://www.tinkercad.com/circuits) · build and program a virtual Arduino circuit in the browser
- read: [Pulse width modulation](https://learn.sparkfun.com/tutorials/pulse-width-modulation) · SparkFun · a second explanation of PWM
- explore: [micro:bit Python editor](https://python.microbit.org/v/3) · try the same ideas in Python with a simulator
- practise: [Electronics AS and A level](https://www.eduqas.co.uk/qualifications/electronics-asa-level/) · Eduqas · specification, past papers and the Data Booklet

Links checked 23 December 2026.
:::

Next: [Sensors, actuators and instrumentation](#eng.sensors)
