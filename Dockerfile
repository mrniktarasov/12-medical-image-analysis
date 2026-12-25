# --- stage 1: builder ---
FROM python:3.12-slim AS builder

WORKDIR /build

RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# --- stage 2: runtime ---
FROM python:3.12-slim AS runtime

RUN apt-get update \
    && apt-get install -y --no-install-recommends libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# create a non-root user
RUN groupadd --system med_user \
    && useradd --system --gid med_user --create-home --home-dir /home/med_user med_user

WORKDIR /srv

COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH" \
    APP_PORT=8000

COPY --chown=med_user:med_user app ./app
COPY --chown=med_user:med_user migrations ./migrations
COPY --chown=med_user:med_user alembic.ini ./alembic.ini

USER med_user

EXPOSE ${APP_PORT}

CMD uvicorn app.main:app --host 0.0.0.0 --port ${APP_PORT}
