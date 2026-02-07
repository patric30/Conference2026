FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Gunicorn for production
RUN pip install gunicorn 

COPY . .

# Environment variable for Flask
ENV FLASK_APP=app.py
ENV FLASK_ENV=production

EXPOSE 5000

# Use Gunicorn to run the application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
