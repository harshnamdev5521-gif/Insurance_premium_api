
# Base image
FROM python:3.11-slim

# workdir
WORKDIR /app

# copy requirements file
COPY requirements.txt .

# install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# copy project files
COPY . .

# port
EXPOSE 5000

# command
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "5000"]
