FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    FLASK_APP=app.py \
    FLASK_ENV=development

RUN apt-get update && apt-get install -y curl unzip

# Copy Python requirements and install them
COPY apps/apply-permit/requirements.txt .
RUN pip install -r requirements.txt

# Copy the application code
COPY apps/apply-permit .

# Get new release distribution assets and move to static directory
# RUN curl -L https://github.com/alphagov/govuk-frontend/releases/download/v5.7.1/release-v5.7.1.zip > govuk_frontend.zip
# RUN unzip -o govuk_frontend.zip -d static
# RUN mv static/assets/* static

EXPOSE 8000

CMD ["python", "app.py"]
