import torch

# Check if CUDA is available
if not torch.cuda.is_available():
    print("CUDA is not available. Exiting.")
else:
    device = torch.device("cuda")
    print(f"Using device: {torch.cuda.get_device_name(0)}")
    print(f"PyTorch CUDA version: {torch.version.cuda}")

    try:
        # Create a random tensor on the GPU
        # This simulates an audio signal for FFT
        test_tensor = torch.randn(1, 16000 * 4, device=device) # 4-second audio at 16kHz
        
        # Perform the FFT operation that was failing
        fft_result = torch.fft.rfft(test_tensor)
        
        print("\nSuccessfully performed torch.fft.rfft on the GPU!")
        print("Your environment seems to be configured correctly.")

    except Exception as e:
        print(f"\nFailed to perform torch.fft.rfft. Error: {e}")
        print("This confirms an issue with your PyTorch/CUDA/Driver setup.")