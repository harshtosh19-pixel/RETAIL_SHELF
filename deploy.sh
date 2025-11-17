#!/usr/bin/env bash
# Simple build and run helper for local testing
IMAGE_NAME=retail-shelf:local

echo "Building Docker image $IMAGE_NAME..."
docker build -t ${IMAGE_NAME} .

echo "Running container (map 8080 -> 8080)..."
docker run --rm -p 8080:8080 ${IMAGE_NAME}
