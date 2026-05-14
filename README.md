# Практическое занятие №3 — Итоговое задание (ОТЛИЧНО)

## CI/CD Pipeline с несколькими окружениями (dev / staging / production)

**Реализовано:**
- Параметризованный запуск
- Условные стадии (тесты, deploy)
- Input-подтверждение для production
- Git-тегирование релизов
- Docker build + push в Docker Hub
- Автоматическое развертывание контейнера
- Уведомления об успехе/ошибке
- Blue Ocean визуализация
- Поддержка webhook (настройте в GitHub как раньше)

**Порты:**
- dev → 8200
- staging → 8201
- production → 8202

Запуск в Jenkins:
1. New Item → Pipeline
2. Pipeline → Definition: "Pipeline script from SCM"
3. Repository URL и Credentials (github-credentials)
4. Script Path: Jenkinsfile
5. Build with Parameters

Готово к использованию!
