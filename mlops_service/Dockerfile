# Stage 1: Build the application with Poetry
FROM python:3.10 as builder

# Set the working directory
WORKDIR /app

# Install Poetry and configure it to install the virtual environment within the project directory
RUN pip install poetry
RUN poetry config virtualenvs.in-project true

# Copy the project files
COPY pyproject.toml poetry.lock* ./

# Install project dependencies
RUN poetry install --no-root --only main

# Stage 2: Create the final, lightweight image for production
FROM python:3.10-slim

# Set the working directory
WORKDIR /app

# Copy the entire virtual environment from the builder stage
COPY --from=builder /app/.venv /app/.venv

# Copy the application code
COPY . /app

# Add the virtual environment's bin directory to the PATH to ensure executables are found
ENV PATH="/app/.venv/bin:$PATH"
ENV OLLAMA_URL="http://host.docker.internal:11434"

# Set the entrypoint to run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
