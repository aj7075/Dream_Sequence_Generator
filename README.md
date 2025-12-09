# Construction of Dreams Using Generative AI

A GUI application that generates sequential dream images using Stable Diffusion, where each image builds upon the previous context to create a continuous narrative.

## Features

- 🎨 **Sequential Image Generation**: Generate a series of images that tell a story
- 🚀 **Fast Generation**: Optimized with DPMSolver scheduler and reduced inference steps (3-4x faster)
- 🎯 **Accurate Prompts**: Each image focuses on its specific event while maintaining scene continuity
- 💻 **User-Friendly GUI**: Built with CustomTkinter for a modern interface
- 🔄 **Contextual Continuity**: Each image builds upon previous events in the sequence

## Requirements

- Python 3.8 or higher
- CUDA-capable GPU (optional, but recommended for faster generation)
- At least 8GB RAM (16GB recommended)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/Construction_Of_Dreams_Using_Generative_AI.git
cd Construction_Of_Dreams_Using_Generative_AI
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python app_updated.py
```

2. Enter your dream sequence prompts separated by `+`:
   - Example: `a knight in armor+riding a horse+entering a castle+fighting a dragon`
   - Example: `sunrise over mountains+clouds rolling in+rain begins to fall+rainbow appears`

3. Click "Generate Dream Sequence" and wait for the images to be generated.

4. Each image will be displayed horizontally, labeled as "Dream Key Event 1", "Dream Key Event 2", etc.

## How It Works

- The application uses Stable Diffusion v1.4 from HuggingFace
- Each prompt in your sequence generates an image
- The model maintains contextual continuity by incorporating elements from previous prompts
- Images are generated with 25 inference steps using the DPMSolver scheduler for optimal speed and quality

## Performance Optimizations

- **DPMSolverMultistepScheduler**: Faster than default scheduler
- **Reduced Inference Steps**: 25 steps instead of 50 (2x speedup)
- **Attention Slicing**: Memory-efficient processing
- **XFormers Support**: Additional memory optimization when available
- **Background Model Loading**: GUI appears immediately while model loads

## Example Prompts

- `a peaceful forest+a deer appears+the deer runs away+a storm begins`
- `floating in space+approaching a planet+landing on the surface+discovering alien life`
- `man with grey hair+wearing a blindfold+jumps over a fence+falls over`

## Notes

- On first run, the Stable Diffusion model will be downloaded from HuggingFace (several GB)
- Generation time depends on your hardware (GPU recommended)
- Each image takes approximately 1-2 minutes on CPU, 10-20 seconds on GPU

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Built with [Stable Diffusion](https://github.com/CompVis/stable-diffusion) by CompVis
- Uses [diffusers](https://github.com/huggingface/diffusers) library by HuggingFace
- GUI built with [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)

