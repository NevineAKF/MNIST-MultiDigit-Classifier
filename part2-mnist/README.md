# 🧠 MNIST Multi-Digit Classifier (MLP & CNN)

This project implements and compares two deep learning models — a **Fully Connected Neural Network (MLP)** and a **Convolutional Neural Network (CNN)** — to classify overlapping hand-written digits from a **multi-digit MNIST dataset**.

---

## 📚 Overview

The dataset extends the classic [MNIST](http://yann.lecun.com/exdb/mnist/) to include **two overlapping digits** in a single 28×28 image.  
The goal is to train models that can correctly recognize **both digits** in each image.

---

## 🧩 Models Implemented

### 1️⃣ Multi-Layer Perceptron (MLP)
- One hidden layer with 64 neurons.
- Two separate output layers for digit1 and digit2.
- Activation: ReLU  
- Optimizer: SGD (learning rate 0.1)
- Performance:
  - **Accuracy (digit1): ~92.6%**
  - **Accuracy (digit2): ~91.8%**

### 2️⃣ Convolutional Neural Network (CNN)
- Conv2D (32 filters, 3×3) + ReLU + MaxPool (2×2)
- Conv2D (64 filters, 3×3) + ReLU + MaxPool (2×2)
- Fully connected layer (128 neurons) + Dropout (0.5)
- Two output layers (digit1, digit2)
- Optimizer: SGD  
- Performance:
  - **Accuracy (digit1): 98.06%**
  - **Accuracy (digit2): 97.83%**

---

## ⚙️ Training Details
- Framework: **PyTorch**
- Dataset split:
  - Train: 90%
  - Validation: 5%
  - Test: 5%
- Epochs: 30
- Batch size: 64  
- Loss function: CrossEntropyLoss  
- Device: CPU  

---

## 📊 Results Summary

| Model | Digit 1 Accuracy | Digit 2 Accuracy | Validation Accuracy |
|:------|:----------------:|:----------------:|:-------------------:|
| MLP   | 92.6%            | 91.8%            | 90–91%              |
| CNN   | **98.1%**        | **97.8%**        | **98%+**            |

> ✅ The CNN model achieved over **98% test accuracy**, satisfying the grading requirement.

---

## 🧪 Key Insights
- The **CNN** significantly outperformed the **MLP**, confirming that convolutional layers capture **spatial hierarchies** in image data.
- Increasing filter depth (32→64) improved generalization.
- Applying **Dropout (0.5)** prevented overfitting and stabilized training.
- Training saturated after ~20 epochs.

---

## 🧰 Files Included
├── part2-twodigit/
│ ├── mlp.py # Fully connected model
│ ├── conv.py # Convolutional model
│ ├── train_utils.py # Training and evaluation functions
│ ├── utils_multiMNIST.py # Dataset preprocessing
│ ├── sample_images/ # Example dataset images
│ └── README.md



---

## 🚀 How to Run
Clone the repository and run each model script:
```bash
git clone https://github.com/USERNAME/MNIST-MultiDigit-Classifier.git
cd MNIST-MultiDigit-Classifier/part2-twodigit

# Train MLP
python mlp.py

# Train CNN
python conv.py



🎓 Author
Nevine Fakhreddin
AI Engineer & MITx MicroMasters Student in Statistics and Data Science



🧩 Acknowledgement
This project was developed as part of the MITx: 6.86x Machine Learning (From Linear Models to Deep Learning) course on edX.