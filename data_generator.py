import pandas as pd
import numpy as np

def generate_data(num_samples=1000):
    np.random.seed(42)
    
    # Generate random data
    data = {
        'Math_Marks': np.random.randint(40, 100, num_samples),
        'Programming_Marks': np.random.randint(40, 100, num_samples),
        'DSA_Marks': np.random.randint(40, 100, num_samples),
        'Communication_Marks': np.random.randint(40, 100, num_samples),
        'Attendance_Percentage': np.random.randint(50, 100, num_samples),
        'Daily_Study_Hours': np.random.uniform(1, 8, num_samples),
        
        # Skill ratings out of 10
        'Python_Skill': np.random.randint(3, 11, num_samples),
        'DSA_Skill': np.random.randint(3, 11, num_samples),
        'Communication_Skill': np.random.randint(3, 11, num_samples),
    }
    
    df = pd.DataFrame(data)
    
    # Calculate a composite score to determine the performance label
    # Max possible score logic:
    # Average Marks: Max 100
    # Attendance: Max 100
    # Study Hours: Max 8 (normalize to 100 -> Hours/8 * 100)
    
    df['Avg_Marks'] = df[['Math_Marks', 'Programming_Marks', 'DSA_Marks', 'Communication_Marks']].mean(axis=1)
    
    # Weighted composite score
    composite_score = (
        0.5 * df['Avg_Marks'] + 
        0.3 * df['Attendance_Percentage'] + 
        0.2 * (df['Daily_Study_Hours'] / 8 * 100)
    )
    
    # Determine Labels
    def get_label(score):
        if score >= 80:
            return 'Excellent'
        elif score >= 65:
            return 'Average'
        else:
            return 'At Risk'
            
    df['Performance_Category'] = composite_score.apply(get_label)
    
    # Drop Avg_Marks as it was just for calculation
    df.drop('Avg_Marks', axis=1, inplace=True)
    
    return df

if __name__ == "__main__":
    print("Generating synthetic student data...")
    df = generate_data(1500)
    df.to_csv("student_data.csv", index=False)
    print("Data generated and saved to student_data.csv successfully!")
    print(df['Performance_Category'].value_counts())
