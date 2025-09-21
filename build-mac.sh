#!/bin/bash

echo "🚀 Начинаем сборку AirCoder для macOS..."

# Устанавливаем переменные окружения
export NODE_ENV=production

# Собираем фронтенд
echo "📦 Сборка фронтенда..."
npm run build

# Собираем Electron приложение для macOS
echo "🖥️  Сборка Electron приложения для macOS..."
npm run electron:build:mac

echo "✅ Сборка завершена! Проверьте папку dist-electron/"
echo "📱 Файл .app находится в dist-electron/mac/"
echo "💿 Файл .dmg находится в dist-electron/"

# Показываем размер файлов
echo "📊 Размеры файлов:"
ls -lh dist-electron/*.dmg 2>/dev/null || echo "DMG файл не найден"
ls -lh dist-electron/mac/*.app 2>/dev/null || echo "APP файл не найден"
