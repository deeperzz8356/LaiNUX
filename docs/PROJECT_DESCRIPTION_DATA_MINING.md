# Project Description (Data Mining and Machine Learning)

## 1. Problem Definition

### Title
Intelligent File Category Prediction for Automated Workspace Organization

### Problem Statement
Modern workspaces contain mixed files such as images, audio, documents, and miscellaneous files. Manual organization is time-consuming and error-prone. The goal of this project is to build a machine learning-based classifier that predicts the category of a file using lightweight metadata (for example: extension and filename patterns), then automatically routes files into the correct folder.

### Objective
1. Predict file category with high accuracy.
2. Reduce manual sorting effort.
3. Integrate the model with an automated organizer pipeline.

### Target Classes
1. Images
2. Audio
3. Documents
4. Others

## 2. Dataset Identification and Selection

### Standard Public Dataset Requirement
To satisfy data mining project standards, the training and evaluation should use a publicly available dataset from a recognized source such as Kaggle or UCI Machine Learning Repository.

### Recommended Dataset (Primary)
Kaggle dataset for file-type/file-category classification using filename and extension metadata.

Suggested source links:
1. Kaggle datasets home: https://www.kaggle.com/datasets
2. Example search keyword on Kaggle: "file type classification", "file extension classification", "document file metadata"

### Alternative Benchmark Dataset (Secondary)
If a direct file-type dataset is not available, use a standard multiclass dataset from UCI to validate the ML pipeline quality:
1. UCI Machine Learning Repository: https://archive.ics.uci.edu/
2. Iris dataset (baseline multiclass benchmark): https://archive.ics.uci.edu/dataset/53/iris

Note: For this project context, the primary choice should remain a file-category dataset from Kaggle to match the file-organization use case.

### Dataset Preparation Steps
1. Keep required columns: filename, extension, category.
2. Clean extension strings (lowercase and consistent format).
3. Remove duplicates and null values.
4. Split into train/test sets (for example 80/20).

## 3. Machine Learning Algorithm Implementation

### Selected Algorithm
Random Forest Classifier (multiclass classification)

### Why This Algorithm
1. Works well on mixed and engineered tabular features.
2. Robust to noisy inputs.
3. Strong baseline performance with minimal tuning.
4. Easy to interpret via feature importance.

### Features Used
1. Encoded file extension.
2. Filename length.
3. Presence of underscore in filename.

### Implementation Flow
1. Encode categorical values using LabelEncoder.
2. Build feature matrix from engineered attributes.
3. Train RandomForestClassifier (for example 100 trees).
4. Evaluate with accuracy, precision, recall, and F1-score.
5. Save model artifact for inference in organizer workflow.

### Integration with Project
The project already includes:
1. Training pipeline for Random Forest model.
2. Model serialization to a reusable .pkl file.
3. Runtime inference module to classify incoming filenames before folder routing.

## 4. Result Interpretation and Visualization

### Evaluation Metrics
1. Accuracy score.
2. Classification report (precision, recall, F1-score per class).
3. Confusion matrix.

### Interpretation Guidelines
1. High diagonal values in confusion matrix indicate correct class predictions.
2. Low precision for a class means false positives are high for that class.
3. Low recall for a class means true samples are being missed.
4. Compare class-wise F1-scores to identify weak categories for retraining.

### Recommended Visualizations
1. Confusion matrix heatmap.
2. Class distribution bar chart.
3. Feature importance bar chart (from Random Forest).
4. Accuracy comparison chart across model versions.

### Example Conclusion Format
"The Random Forest model achieved strong multiclass performance for automated file segregation. Most errors occurred between Documents and Others, suggesting additional features (for example keyword tokens from filename) can further improve class separation."

## 5. Final Project Summary

This project applies data mining and machine learning to automate workspace organization. A standard public dataset (Kaggle/UCI source) is used to train and validate a Random Forest multiclass classifier. The model is evaluated with standard metrics and visualized with confusion matrix and feature-importance charts. The final system supports practical, real-time file categorization and can be improved continuously through retraining.
