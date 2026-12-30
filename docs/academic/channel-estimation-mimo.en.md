# Channel Estimation and Equalization for MIMO Systems

**Period**: 2017/2018

**Role**: author, during the Master's degree in Telecommunications Engineering

**Context**: first assignment of a signal processing course at Politecnico di Milano, academic year 2017/2018, submitted in January 2018

**Technologies**: MATLAB

## The problem

A MIMO system has several antennas at both the transmitter and the receiver, and each receiving antenna picks up the sum of everything transmitted. With three antennas per side there are nine paths to estimate. The way to do it is to send a sequence the receiver already knows, here repeated blocks of twenty samples, and work out the channel by comparing what arrives with what was sent. Noise makes this harder, because it is correlated across the three lines.

```mermaid
flowchart TD
  T["Known sequences, blocks of 20 samples"] --> C["Simulated 3x3 channel"]
  R["Noise correlated across lines"] --> C
  C --> Y["Received signals"]
  Y --> S["Maximum likelihood channel estimate"]
  Y --> D["Signal recovery with known channel: ML and MMSE"]
  S --> E["Mean square error"]
  D --> E
  L["Cramér-Rao bound"] --> E
```

## Estimating the channel

The nine coefficients are stacked into one vector and the problem stays linear. The Kronecker product keeps the resulting matrices compact, both on paper and in code. Each simulation is repeated up to eight hundred times, and the mean square error is compared with the Cramér-Rao bound, the lowest error an unbiased estimator can reach.

The most instructive case is a channel with memory, where each path goes from one to five coefficients, 45 in total. The report gives two solutions. The first uses the periodicity of the sequences and treats the first and last blocks as if they matched the central ones: far less computation, but the error ends up about three times above the bound. The second sets everything up as a single convolution, costs more, and reaches the bound in simulation.

## Recovering the signals

The last part turns the question around: the channel is known and the transmitted signals are what we are after. I compared maximum likelihood (ML) with the minimum mean square error estimator (MMSE), which also knows the statistics of the signal. When noise dominates, that knowledge lowers the error; when the signal is strong, the two methods give the same result.

This is simulation work only, with no measurements on a real channel. Formulas, plots and code are in the [full PDF](https://drive.proton.me/urls/X17ZP29GR4#zwkFN_Cx9ipD).
