import onnxruntime
import numpy as np
import time
import os

# --- CONFIGURATION ---
model_file = "resnet50-v2-7.onnx"
config_file = "vaip_config.json"

def main():
    print("--------------------------------------------------")
    print("Ryzen AI Hybrid Testbench")
    print("--------------------------------------------------")

    # 1. Define the Priority List
    # Correct Tuple Format: ('ProviderName', {OptionsDict})
    providers = [
        ('VitisAIExecutionProvider', {
            'config_file': config_file,
            'cacheDir': './cache',
            'cacheKey': 'model_cache'
        }),
        'CPUExecutionProvider'
    ]

    print(f"[1] Loading Model: {model_file}")
    if not os.path.exists(model_file):
        print("ERROR: Model file not found! Did the download fail?")
        return

    try:
        # 2. Create the Inference Session
        session = onnxruntime.InferenceSession(model_file, providers=providers)
        
        # 3. Check who actually picked up the phone
        active_providers = session.get_providers()
        print(f"[2] Active Provider: {active_providers[0]}")
        
        if 'VitisAIExecutionProvider' in active_providers:
            print(">>> SUCCESS: RUNNING ON NPU (Vitis AI) <<<")
        else:
            print(">>> NOTICE: Running on CPU (Standard Fallback) <<<")
            print("    (This is expected until the Vitis AI plugin is installed)")

        # 4. Generate Dummy Data (Standard ResNet Input: 1x3x224x224)
        input_name = session.get_inputs()[0].name
        input_data = np.random.rand(1, 3, 224, 224).astype(np.float32)

        # 5. Run Inference
        print("[3] Running Inference Loop (5 passes)...")
        start = time.time()
        for i in range(5):
            session.run([], {input_name: input_data})
        end = time.time()

        print(f"[4] Benchmark Complete.")
        print(f"    Total Time: {end - start:.4f} seconds")
        print("--------------------------------------------------")

    except Exception as e:
        print(f"CRITICAL FAILURE: {e}")

if __name__ == "__main__":
    main()
