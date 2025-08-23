from typing import Optional
import torch
from PIL import Image
import torchvision.transforms as T

class CartoonGANTS:
    def __init__(self, model_path: str, device: str = "auto"):
        if device == "auto":
            device = "cuda" if torch.cuda.is_available() else "cpu"
        self.device = torch.device(device)
        
        self.model = torch.jit.load(model_path, map_location=self.device)
        self.model.eval()
        
        self.to_tensor = T.Compose([
            T.ToTensor(),
        ])
        self.to_pil = T.ToPILImage()
        
    @torch.inference_mode()
    def __call__(self, image: Image.Image) -> Image.Image:
        x = self.to_tensor(image).unsqueeze(0).to(self.device)
        
        if self.device.type == 'cuda':
            x = x.to(memory_format=torch.channels_last)
            
            y = self.model(x)
            if isinstance(y, (list,tuple)):
                y = y[0]
            y = y.squeeze(0).detach().cpu()
            out = self.to_pil(y.clamp(0, 1))
            return out