import torch.nn as nn
from einops import rearrange 
import torch.nn.functional as F

class mlp(nn.Module):  
    def __init__(self, num_i, num_h, num_o, dropout) -> None:  
        super().__init__()  
        
        self.fc1 = nn.Linear(in_features=num_i, out_features=num_h)  
        self.fc2 = nn.Linear(in_features=num_h, out_features=num_h)  
        self.fc3 = nn.Linear(in_features=num_h, out_features=num_h)  
        self.fc4 = nn.Linear(in_features=num_h, out_features=num_h)  
        self.denseblock = nn.Linear(in_features=num_h, out_features=num_o)  
        self.out = nn.Linear(num_o, 1)  
        self.dropout = nn.Dropout(dropout)  
        self.sigmoid = nn.Sigmoid()  
        
        
                
    def forward(self, x):  
        x = rearrange(x, 'b c n -> b (c n)')  
        x1 = F.relu(self.fc1(x))
        x1 = self.dropout(x1)
        x2 = F.relu(self.fc2(x1))
        x2 = self.dropout(x2)
        x3 = F.relu(self.fc3(x2))
        x3 = self.dropout(x3)
        x4 = F.relu(self.fc4(x3))
        x4 = self.dropout(x4)
        x5 = F.relu(self.denseblock(x4))
        x5 = self.dropout(x5)
        x6 = self.out(x5)
        output = self.sigmoid(x6)
        if self.training:
            self._update_utilities(x1, x2, x3, x4)
        
        return (x1, x2, x3, x4, x5, x6, output)

