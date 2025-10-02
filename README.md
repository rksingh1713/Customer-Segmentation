# Customer Segmentation AI App

A Flask-based web application that uses machine learning to predict customer segments based on demographic and behavioral data.

## Features
- AI-powered customer segmentation
- Real-time prediction interface
- Responsive web design
- Customer analytics dashboard

## Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and go to `http://localhost:5000`

## Deployment on Render

### Method 1: Using GitHub (Recommended)

1. **Push to GitHub:**
   - Create a new repository on GitHub
   - Push your code to the repository:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Render:**
   - Go to [render.com](https://render.com) and sign up/login
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure the service:
     - **Name:** customer-segmentation-app
     - **Environment:** Python 3
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `gunicorn --bind 0.0.0.0:$PORT app:app`
     - **Instance Type:** Free (or paid as needed)
   - Click "Create Web Service"

### Method 2: Manual Upload

1. Create a ZIP file of your project (exclude .git folder if present)
2. Go to Render dashboard
3. Click "New +" → "Web Service" 
4. Choose "Deploy an existing image or build from source code"
5. Upload your ZIP file
6. Configure as above

### Environment Variables (if needed)
- No additional environment variables required for basic deployment
- For production, you might want to set `FLASK_ENV=production`

### Files Created for Render Deployment:
- `requirements.txt` - Python dependencies
- `Procfile` - Process configuration
- `runtime.txt` - Python version specification
- `render.yaml` - Render configuration (optional)
- `.gitignore` - Files to ignore in version control

## Project Structure
```
customer_segmentation_app/
├── app.py                    # Main Flask application
├── customer_segmentation.pkl # Trained ML model
├── scaler.pkl               # Data scaler for preprocessing
├── Mall_Customers.csv       # Dataset
├── requirements.txt         # Python dependencies
├── Procfile                 # Render deployment configuration
├── runtime.txt              # Python version
├── render.yaml              # Render service configuration
├── .gitignore              # Git ignore file
├── static/
│   └── style.css           # CSS styles
└── templates/
    └── index.html          # HTML template
```

## Usage
1. Enter customer details (Gender, Age, Annual Income, Spending Score)
2. Click "Predict Segment" 
3. View the predicted customer segment with description

## Model Information
The app uses a pre-trained machine learning model to classify customers into different segments based on:
- Gender (Male/Female)
- Age (18-100 years)
- Annual Income (0-200k)
- Spending Score (1-100)

## Support
If you encounter any issues during deployment, check:
- All required files are present
- requirements.txt contains all dependencies
- Build logs in Render dashboard for error messages