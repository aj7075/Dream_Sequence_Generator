import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
import customtkinter as ctk
from tkinter import ttk
from PIL import Image, ImageTk
import io
import threading
import time

# Check if GPU is available, otherwise use CPU
device = "cuda" if torch.cuda.is_available() else "cpu"

# Global variable for the pipeline
pipe = None
model_loading = False

def load_model():
    """Load the Stable Diffusion model in the background"""
    global pipe, model_loading
    model_loading = True
    print("Loading Stable Diffusion model... This may take a few minutes on first run.")
    pipe = StableDiffusionPipeline.from_pretrained("CompVis/stable-diffusion-v1-4")
    # Disable safety checker for faster generation
    pipe.safety_checker = None
    pipe.requires_safety_checker = False

    # Use faster scheduler for speed optimization
    pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)

    # Enable attention slicing for memory efficiency and speed
    if hasattr(pipe, 'enable_attention_slicing'):
        pipe.enable_attention_slicing(1)

    if device == "cuda" and torch.cuda.is_available():
        pipe = pipe.to(torch.float16)
        # Enable memory efficient attention if available
        if hasattr(pipe, 'enable_xformers_memory_efficient_attention'):
            try:
                pipe.enable_xformers_memory_efficient_attention()
            except:
                pass  # xformers not available, continue without it
    pipe.to(device)
    model_loading = False
    print("Model loaded successfully!")
    # Update button state
    generate_button.configure(state="normal", text="Generate Dream Sequence")

# Function to generate a sequence of images with evolving context
def generate():
    # Check if model is loaded
    if pipe is None:
        status_label.configure(text="Please wait, model is still loading...", text_color="orange")
        app.after(100, generate)  # Try again in 100ms
        return
    
    if model_loading:
        status_label.configure(text="Model is loading, please wait...", text_color="orange")
        app.after(100, generate)  # Try again in 100ms
        return
    
    status_label.configure(text="", text_color="white")
    prompt_text = prompt.get()
    if prompt_text:
        # Split the input into individual prompts
        prompts = prompt_text.split("+")

        # Clear previous images and loading bars
        for widget in images_frame.winfo_children():
            widget.destroy()

        # Generate images in a separate thread to keep the GUI responsive
        threading.Thread(target=generate_sequence, args=(prompts,)).start()

def generate_sequence(prompts):
    previous_context = ""

    for idx, p in enumerate(prompts):
        # Labels and progress bars for "Understanding Prompt" and "Generating Image"
        understanding_label = ctk.CTkLabel(images_frame, text="Understanding Prompt")
        understanding_label.grid(row=0, column=idx, padx=10, pady=5)

        progress_bar_percent = ttk.Progressbar(images_frame, orient="horizontal", length=200, mode="determinate")
        progress_bar_percent.grid(row=1, column=idx, padx=10, pady=5)

        generating_label = ctk.CTkLabel(images_frame, text="Generating Image")
        generating_label.grid(row=2, column=idx, padx=10, pady=5)

        progress_bar_animated = ttk.Progressbar(images_frame, orient="horizontal", length=200, mode="indeterminate")
        progress_bar_animated.grid(row=3, column=idx, padx=10, pady=5)
        progress_bar_animated.start(10)  # Start moving the animated progress bar

        # Update progress bar quickly without fake delays
        progress_bar_percent['value'] = 50
        images_frame.update_idletasks()

        # Create prompt: prioritize current event for accuracy, add minimal context for continuity
        current_prompt = p.strip()
        if previous_context and idx > 0:
            # Use current prompt as main subject, add previous context as scene setting
            # This ensures the current event is accurately depicted
            first_prev = previous_context.split(',')[0].strip() if previous_context else ''
            evolving_prompt = f"{current_prompt}, scene continues from {first_prev}, high quality, detailed"
        else:
            # First image: use prompt directly with quality modifiers
            evolving_prompt = f"{current_prompt}, high quality, detailed"

        # Generate image with optimized settings for speed
        # Reduced steps from 50 to 25 for 2x speed improvement
        # Higher guidance scale for better prompt adherence
        output = pipe(
            evolving_prompt, 
            num_inference_steps=25,  # Reduced from default 50 for faster generation
            guidance_scale=9.0,  # Slightly increased for better prompt accuracy
            height=512,
            width=512
        )
        
        # Update progress to 100%
        progress_bar_percent['value'] = 100
        images_frame.update_idletasks()
        image = output.images[0]

        # Stop and remove progress bars after image generation is complete
        progress_bar_animated.stop()
        progress_bar_animated.grid_forget()
        generating_label.grid_forget()
        progress_bar_percent.grid_forget()
        understanding_label.grid_forget()

        # Convert the image to a format suitable for Tkinter display
        img_bytes = io.BytesIO()
        image.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        img = Image.open(img_bytes)

        # Resize the image for display
        img.thumbnail((500, 500))
        img_tk = ImageTk.PhotoImage(img)

        # Display the image in a horizontal manner
        img_label = ctk.CTkLabel(images_frame, image=img_tk, text="")
        img_label.image = img_tk
        img_label.grid(row=0, column=idx, padx=10, pady=5)  # Place each image in a new column

        # Add a text label below each image with "Dream Key Event X"
        text_label = ctk.CTkLabel(images_frame, text=f"Dream Key Event {idx + 1}")
        text_label.grid(row=4, column=idx, padx=10, pady=5)

        # Update previous context - store just the key element for next iteration
        # This prevents prompt bloat and keeps each image focused on its event
        if previous_context:
            previous_context = f"{previous_context.split(',')[0]}, {p.strip()}"
        else:
            previous_context = p.strip()

# Set up the GUI using customtkinter
app = ctk.CTk()
app.geometry("800x400")
app.title("Dream Constructor with Contextual Continuity 2058_59_66")

prompt_label = ctk.CTkLabel(app, text="Enter key events (separated by '+'):")
prompt_label.pack(pady=10)

prompt = ctk.CTkEntry(app, width=600)
prompt.pack(pady=10)

status_label = ctk.CTkLabel(app, text="Loading model in background...", text_color="orange")
status_label.pack(pady=5)

generate_button = ctk.CTkButton(app, text="Loading Model...", command=generate, state="disabled")
generate_button.pack(pady=10)

# Start loading model in background thread
threading.Thread(target=load_model, daemon=True).start()

# Frame to display the generated images and progress bars in a horizontal manner
images_frame = ctk.CTkFrame(app)
images_frame.pack(pady=10, fill="both", expand=True)

app.mainloop()

#man with grey hair+wearing a blindfold+jumps over a fence+falls over