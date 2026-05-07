# Agentic Student Performance Analyzer & Career Recommendation System

This is a complete AI/ML project that analyzes student profiles (marks, attendance, study hours, skills, and interests), predicts their performance category ("Excellent", "Average", "At Risk"), and provides agentic, personalized career recommendations and study plans.

## Features
- **Machine Learning Model:** Uses a trained Random Forest Classifier to predict student performance.
- **Agentic Logic:** Provides dynamic feedback, identifies weak areas, and crafts a weekly study plan.
- **Career Recommendation:** Recommends suitable tech careers with reasoning based on the user's skill set and interests.
- **3D UI/UX:** Built with Streamlit, featuring custom CSS for a modern, glassmorphic 3D interface.
- **Interactive Visualizations:** Includes skill radar charts and sample distribution histograms using Plotly.

## Setup Instructions

1. **Install Dependencies:**
   Ensure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Data:**
   Run the data generator to create a synthetic dataset (`student_data.csv`):
   ```bash
   python data_generator.py
   ```

3. **Train the Model:**
   Train the Random Forest model (this will create `model.pkl` and `scaler.pkl`):
   ```bash
   python model_trainer.py
   ```

4. **Run the Application:**
   Start the Streamlit application:
   ```bash
   streamlit run app.py
   ```

Enjoy exploring the application!
