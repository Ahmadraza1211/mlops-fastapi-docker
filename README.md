# MLOps FastAPI Model Deployment on Render

This repository contains the containerized FastAPI microservice ready for deployment on **Render** (alternative to Hugging Face Spaces).

---

## 📁 Repository Structure
- `main.py`: FastAPI server with `/`, `/docs`, and `/predict` endpoints.
- `train.py`: Script to train and output `model.joblib`.
- `model.joblib`: Serialized machine learning model (RandomForest on Iris dataset).
- `requirements.txt`: Python package dependencies.
- `Dockerfile`: Production container definition configured for Render's dynamic `$PORT`.
- `test_client.py`: Verification script to send programmatic inference requests.
- `.dockerignore` & `.gitignore`: Clean build exclusion rules.

---

## 🚀 How to Run Locally

### 1. (Optional) Re-train the Model
```bash
python train.py
```

### 2. Start the FastAPI API Server
```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```
- Open browser at: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 3. Test the Endpoint Locally
In another terminal:
```bash
python test_client.py http://127.0.0.1:8000
```

---

## 🐳 Test with Docker Locally (Optional)

```bash
docker build -t mlops-fastapi-demo .
docker run -p 10000:10000 mlops-fastapi-demo
```
- Test at: [http://127.0.0.1:10000/docs](http://127.0.0.1:10000/docs)

---

## ☁️ Deploy to Render (Step-by-Step)

### Step 1: Push this folder to a GitHub Repository
1. Initialize a new repo for this task:
   ```bash
   git init
   git add .
   git commit -m "Initial MLOps FastAPI deployment"
   ```
2. Create a new repository on [GitHub](https://github.com/new).
3. Push to GitHub:
   ```bash
   git remote add origin https://github.com/<YOUR_USERNAME>/<YOUR_REPO_NAME>.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Create Web Service on Render
1. Go to [https://dashboard.render.com](https://dashboard.render.com).
2. Click **+ New** > **Web Service**.
3. Choose **Build and deploy from a Git repository** and connect your GitHub repo.
4. Fill in the service configuration:
   - **Name**: `mlops-fastapi-lab` (or your choice)
   - **Region**: Closest to you (e.g. `Singapore` or `Frankfurt`)
   - **Branch**: `main`
   - **Language / Runtime**: **Docker** *(or choose Python 3 with Build Command: `pip install -r requirements.txt` and Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`)*
   - **Instance Type**: **Free**
5. Click **Deploy Web Service**.

---

## 🧪 Verification & Deliverables

Once Render displays **Live**:
1. **Public Web Service URL**: `https://<service-name>.onrender.com`
2. **Swagger Docs URL**: `https://<service-name>.onrender.com/docs`
3. **Verify Programmatically**:
   ```bash
   python test_client.py https://<service-name>.onrender.com
   ```
4. Take a screenshot showing a `200 OK` response with prediction output for your submission.
