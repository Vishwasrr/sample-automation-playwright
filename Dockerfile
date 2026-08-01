FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN python -m pip install --upgrade pip && \
    python -m pip install --root-user-action=ignore --no-cache-dir -r requirements.txt && \
    python -m playwright install --with-deps chromium

COPY . .

ENV GITLAB_CI=true
ENV BROWSER=chromium

CMD ["sh", "-c", "python -m pytest && python -m reports.report_generator.generate_report"]