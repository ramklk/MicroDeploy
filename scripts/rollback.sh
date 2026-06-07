#!/bin/bash

echo "Stopping containers..."

docker-compose down

echo "Starting previous deployment..."

docker-compose up -d

echo "Rollback completed"