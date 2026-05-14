#!/usr/bin/env python3
"""
Простое Flask-приложение для демонстрации CI/CD (расширенное для multi-env)
"""
from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

@app.route('/')
def hello():
    """Главная страница"""
    student_name = os.environ.get('STUDENT_NAME', 'Student')
    env = os.environ.get('ENVIRONMENT', 'unknown')
    build = os.environ.get('BUILD_NUMBER', '0')
    return f"""
    <html>
        <head><title>CI/CD Demo — {env}</title></head>
        <body style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h1 style="color: #4CAF50;">✅ Hello from Jenkins CI/CD Pipeline!</h1>
            <p><strong>Student:</strong> {student_name}</p>
            <p><strong>Hostname:</strong> {socket.gethostname()}</p>
            <p><strong>Environment:</strong> <span style="color:#2196F3;">{env}</span></p>
            <p><strong>Version:</strong> 1.0.{build}</p>
            <p><strong>Status:</strong> <span style="color:#4CAF50;">RUNNING</span></p>
        </body>
    </html>
    """

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "python-app",
        "environment": os.environ.get('ENVIRONMENT', 'unknown'),
        "build": os.environ.get('BUILD_NUMBER', '0')
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
