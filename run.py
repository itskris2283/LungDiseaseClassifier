import os
import subprocess
import sys

def check_requirements():
    """Check if all required packages are installed"""
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            check=True
        )
        print("All requirements installed successfully.")
        return True
    except subprocess.CalledProcessError:
        print("Failed to install requirements.")
        return False

def train_model():
    """Train the lung disease classifier model using DenseNet121"""
    print("\n=== Training the Lung Disease Classifier Model (DenseNet121) ===")
    try:
        subprocess.run([sys.executable, "lung_disease_classifier.py"], check=True)
        print("Model training completed successfully.")
        return True
    except subprocess.CalledProcessError:
        print("Model training failed.")
        return False

def run_streamlit_app():
    """Run the Streamlit app"""
    print("\n=== Starting the Streamlit App ===")
    try:
        subprocess.run(["streamlit", "run", "app.py"], check=True)
        return True
    except subprocess.CalledProcessError:
        print("Failed to start Streamlit app.")
        return False
    except FileNotFoundError:
        print("Streamlit not found. Make sure it's installed correctly.")
        return False

def main():
    print("=== Lung Disease Classifier with DenseNet121 Setup ===")
    
    # Check if model file already exists
    model_exists = os.path.exists("lung_disease_classifier_densenet121.keras")
    
    # Install requirements
    if not check_requirements():
        print("Failed to install requirements. Exiting.")
        return
    
    # Ask user if they want to train the model
    if model_exists:
        train_choice = input("\nDenseNet121 model file already exists. Do you want to retrain it? (y/n): ").lower()
        should_train = train_choice == 'y'
    else:
        print("\nNo trained DenseNet121 model found. Model training is required.")
        should_train = True
    
    # Train model if needed
    if should_train and not train_model():
        print("Model training failed. Cannot continue without a trained model.")
        return
    
    # Run Streamlit app
    print("\nStarting the Streamlit app for making predictions with DenseNet121...")
    run_streamlit_app()

if __name__ == "__main__":
    main()