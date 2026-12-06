from ultralytics import YOLO

model = YOLO(r"C:\Users\hp\OneDrive\Desktop\AliModel\Alinew.pt")
model(source=0, show=True)