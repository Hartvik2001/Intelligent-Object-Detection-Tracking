import torch
import time

device = "cuda"

print(torch.cuda.get_device_name(0))

a = torch.randn(10000, 10000, device=device)
b = torch.randn(10000, 10000, device=device)

for i in range(30):
    c = a @ b
    print(f"Iteration {i+1}")
    time.sleep(1)