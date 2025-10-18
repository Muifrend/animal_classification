import matplotlib.pyplot as plt 
import numpy as np 
import os 
import PIL 
import tensorflow as tf 
from tensorflow import keras 
from tensorflow.keras import layers 
from tensorflow.keras.models import Sequential
import pathlib 
import kagglehub

path = "/home/andrew/.cache/kagglehub/datasets/rafsunahmad/choose-your-pet/versions/1/pets"
path = pathlib.Path(path)
image_count = len(list(path.glob('*/*.jpg')))
print(f"Total images found: {image_count}")
abyssinian = list(path.glob('Abyssinian/*.jpg'))
PIL.Image.open(str(abyssinian[0]))
