from run import fit, TinyGPT
import torch
torch.set_num_threads(1)
torch.manual_seed(7)
model = TinyGPT()
fit(model, 500)
