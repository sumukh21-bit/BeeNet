from torchvision import datasets, transforms
from torch.utils.data import DataLoader

def get_dataloaders():

    transform_train = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomHorizontalFlip(),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406],
                             [0.229, 0.224, 0.225])
    ])

    transform_test = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406],
                             [0.229, 0.224, 0.225])
    ])
    train = datasets.ImageFolder(r'C:\BeeNet\data\train', transform=transform_train)
    val   = datasets.ImageFolder(r'C:\BeeNet\data\val',   transform=transform_test)
    test  = datasets.ImageFolder(r'C:\BeeNet\data\test',  transform=transform_test)

    train_loader = DataLoader(train, batch_size=32, shuffle=True)
    val_loader   = DataLoader(val, batch_size=32)
    test_loader  = DataLoader(test, batch_size=32)


  



    return train_loader, val_loader, test_loader