# adding comment to check push to the branch and create PR
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail \
  http://localhost:8501/_stcore/health || exit 1

ENTRYPOINT ["streamlit", "run", \
  "ui/streamlit_app.py", \
  "--server.port=8501", \
  "--server.address=0.0.0.0", \
  "--server.headless=true"]
