<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Miiikuuu/MiiiKuuu/main/assets/kalton-duo.webp"><img align="right" src="https://raw.githubusercontent.com/Miiikuuu/MiiiKuuu/main/assets/kalton-duo.webp" width="80" height="80" alt="Kalton spins solo, then a second Kalton joins in" /></picture>

### <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Miiikuuu/MiiiKuuu/main/assets/greeting-dark.svg"><img src="https://raw.githubusercontent.com/Miiikuuu/MiiiKuuu/main/assets/greeting.svg" width="192" height="30" alt="Oh, you're here."></picture>

![currently: in search of lost cycles](./assets/lost-cycles.svg)

I work on AI infrastructure and high-performance computing across GPUs and NPUs.  
Lately, I’ve been tuning kernels and exploring how to schedule inference workloads and manage the KV cache.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Miiikuuu/MiiiKuuu/output/github-contribution-grid-snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Miiikuuu/MiiiKuuu/output/github-contribution-grid-snake.svg" alt="Sakura snake animation of my GitHub contributions" width="100%">
</picture>

## Open-source contributions

A few changes merged into upstream projects, focused on CUDA build tooling, inference recipes, and accelerator kernel reliability:

| Upstream | Merged contribution |
| --- | --- |
| **Kokkos** | [`nvcc_wrapper` split-compilation flags](https://github.com/kokkos/kokkos/pull/9786) |
| **vLLM Recipes** | [Ascend 310P3 hardware profile](https://github.com/vllm-project/recipes/pull/1103) |
| **vLLM Recipes** | [Ascend 910B3 / 910B4 single-NPU profiles](https://github.com/vllm-project/recipes/pull/1267) |
| **vLLM Ascend Recipes** | [PaddleOCR-VL recipes for A2 and 310P](https://github.com/vllm-ascend/vllm-ascend-recipes/pull/101) |
| **vLLM Recipes** | [Hardware-aware recipe selection and API consistency](https://github.com/vllm-project/recipes/pull/1268) |
| **vLLM** | [PaddleOCR-VL shared recipe and owner overlay integration](https://github.com/vllm-project/vllm/pull/65894) |
| **vLLM Ascend** | [PaddleOCR-VL single-NPU Ascend recipe](https://github.com/vllm-project/vllm-ascend/pull/21195) |
| **Flash Linear Attention** | [Ascend A2 backward DV workspace alignment fix](https://github.com/fla-org/flash-linear-attention/pull/2328) |
| **Flash Linear Attention** | [Ascend KDA gate-gradient precision fix](https://github.com/fla-org/flash-linear-attention/pull/2333) |
