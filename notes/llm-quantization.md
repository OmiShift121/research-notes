# LLM Quantization - reading notes

Quantization maps float weights to low-bit integers to shrink memory and
speed up inference. Most of the science is in deciding *how* to round.

## PTQ vs QAT
- Post-training quantization (PTQ): calibrate on a small sample, no retraining.
- Quantization-aware training (QAT): simulate rounding during training.

## GPTQ
Second-order (Hessian) information, layer by layer. Approximates the error
each weight change would cause, and fixes it by adjusting the remaining
weights. 4-bit weights, fp16 activations. Good quality, needs calibration data.

## AWQ (Activation-aware Weight Quantization)
Observation: a small fraction of weight channels dominates activation
magnitude. Protect them (scale before quantizing) instead of rounding them
away. Cheaper than GPTQ, robust across models.

## SmoothQuant (W8A8)
Weights are easy to quantize; activations have outliers. Migrate the
difficulty from activations to weights with a per-channel scale:

    Y = (X / s) * (W * s)

Gets you int8 weights and int8 activations.

## open questions
- how do the error bounds behave for attention vs MLP blocks?
- can per-head quantization help? heads have very different activation stats.
- KV cache quantization: what is actually lost at 4 bits?

## reading list
- Frantar et al., GPTQ (2022)
- Lin et al., AWQ (2023)
- Xiao et al., SmoothQuant (2022)
