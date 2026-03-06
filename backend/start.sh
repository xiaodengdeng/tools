#!/bin/bash

echo "启动后端服务..."
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
