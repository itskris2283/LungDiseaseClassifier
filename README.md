# Lung Disease Classifier with DenseNet121

This project implements a deep learning model using DenseNet121 architecture to classify X-ray images of lungs into different disease categories. The system includes a trained model and a Streamlit web application for making predictions on new X-ray images.

## Project Structure

```
LungDiseaseClassifier/
├── Lung Disease Dataset/
│   ├── train/
│   ├── val/
│   └── test/
├── lung_disease_classifier.py     # DenseNet121 model training script
├── app.py                         # Streamlit application
├── run.py                         # Automation script
├── requirements.txt               # Dependencies
├── lung_disease_classifier_densenet121.keras  # Trained model (after training)
├── training_history.png           # Training metrics visualization
└── confusion_matrix.png           # Model evaluation visualization
```

## Setup and Installation

1. Clone this repository or download the project files.

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Ensure the dataset is organized in the correct structure with train, validation, and test sets.

## Usage

### Training the Model

To train the DenseNet121 model on the lung disease dataset:

```
python lung_disease_classifier.py
```

This script will:
- Load and preprocess the dataset
- Build a DenseNet121 model with transfer learning
- Train the model in two phases (frozen and fine-tuning)
- Evaluate the model on the test set
- Save the trained model as `lung_disease_classifier_densenet121.keras`
- Generate visualizations of training history and confusion matrix

### Running the Streamlit App

To use the web application for making predictions:

```
streamlit run app.py
```

This will start a local web server where you can upload X-ray images and get predictions.

### Automated Workflow

For a simplified workflow, use the `run.py` script:

```
python run.py
```

This script will:
- Check and install required dependencies
- Train the model if needed or use an existing one
- Launch the Streamlit application

## Model Architecture

This project uses DenseNet121, a powerful convolutional neural network architecture with dense connections between layers. Key features include:

- Pre-trained weights from ImageNet for transfer learning
- Two-phase training approach:
  1. Initial training with frozen base layers
  2. Fine-tuning with the last 30 layers unfrozen
- Data augmentation for improved generalization
- Dropout and batch normalization for regularization

## Expected Outputs

After training, the model will generate:

1. A trained model file (`lung_disease_classifier_densenet121.keras`)
2. A plot of training and validation accuracy/loss (`training_history.png`)
3. A confusion matrix visualization (`confusion_matrix.png`)
4. Classification metrics in the console output

## Medical Disclaimer

This tool is for educational and research purposes only. It is not intended to be a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of a physician or other qualified health provider with any questions regarding a medical condition.

## License

This project is available for educational and research purposes. Please respect the licenses of the underlying libraries and frameworks used in this project.