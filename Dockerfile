# A small, reproducible image for running the API scripts.
FROM python:3.11-slim

# Do not write .pyc files and stream logs straight out.
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first so this layer is cached between builds.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project.
COPY . .

# Default: show the to-do summary for employee 1.
# Override at run time, for example:
#   docker run --rm alu-back-end api/2-export_to_JSON.py 2
ENTRYPOINT ["python3"]
CMD ["api/0-gather_data_from_an_API.py", "1"]
