#!/bin/bash

echo "Checking Services..."

curl -s http://localhost/auth
echo

curl -s http://localhost/data
echo

curl -s http://localhost:8001/health
echo

curl -s http://localhost:8002/health
echo