# NVIDIA Cosmos: model map

Checked on 2 December 2026. Versions, sizes and licences move fast: confirm on the model card before quoting a number.

| Family | Input to output | Kind | Sizes | Source |
|---|---|---|---|---|
| Cosmos 3 Reasoner | text, image or video to text, which may include 2D or 3D points and boxes | autoregressive vision-language model (the reasoner tower) | Nano 16B, Super 64B | [Cosmos 3 blog, 31 May 2026](https://developer.nvidia.com/blog/develop-physical-ai-reasoning-world-and-action-models-with-nvidia-cosmos-3/), [model card](https://build.nvidia.com/nvidia/cosmos3-nano-reasoner/modelcard) |
| Cosmos 3 Generator | text, image, video or action to video and/or action | diffusion (the generator tower), always run with the reasoner | Nano 16B, Super 64B | Cosmos 3 blog |
| Cosmos Predict 2.5 | text, image or video to future video, up to about 30 s, multi-view | diffusion; Cosmos Reason 1 is its text encoder | 2B | [Hugging Face blog](https://huggingface.co/blog/nvidia/cosmos-predict-and-transfer2-5) |
| Cosmos Transfer 2.5 | video plus control maps (edge, depth, segmentation, blur) to a more realistic video | controlled diffusion | 2B | Hugging Face blog |
| Cosmos Reason 1 | video plus text to step-by-step text | vision-language model, post-trained with SFT then RL | 7B | [post-training blog](https://developer.nvidia.com/blog/maximize-robotics-performance-by-post-training-nvidia-cosmos-reason), [paper](https://arxiv.org/abs/2503.15558) |

Cosmos 3 facts from the model card: context up to 256K tokens; video input recommended at 4 fps; served with vLLM; tested in BF16 only; the Reasoner ships as a NIM container, the Generator NIM was announced but not yet out. NVFP4 quantization is quoted at up to 2x faster inference. Licence: OpenMDW 1.1, commercial use allowed.

Benchmarks NVIDIA cites for Cosmos 3: PAI-Bench, Physics-IQ, R-Bench (structural consistency, physical plausibility, execution completeness), RoboLab (robot policies in simulation), VANTAGE-Bench. Human evaluation asks yes or no questions on four axes: semantic alignment, physical laws, geometric reasoning, visual integrity.

Tools around the models: Cosmos Cookbook (post-training recipes), Cosmos Curator (video curation), Cosmos Evaluator (scores generated video), Cosmos Dataset Search, Isaac Sim and Isaac Lab (robot simulation and policy training), Omniverse (3D platform; scenes in USD).

Not yet confirmed from a model card: Cosmos Reason 2 and Cosmos Policy. Check before relying on either name.
