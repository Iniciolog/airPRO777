# AirCoder - Electron Desktop Application

AirCoder теперь доступен как настольное приложение для macOS, Windows и Linux!

## 🚀 Быстрый старт

### Разработка
```bash
# Установка зависимостей
npm install

# Запуск в режиме разработки (веб-версия)
npm run dev

# Запуск Electron приложения в режиме разработки
npm run electron:dev
```

### Сборка для продакшена

#### macOS
```bash
# Автоматическая сборка с помощью скрипта
./build-mac.sh

# Или вручную
npm run electron:build:mac
```

#### Windows
```bash
npm run electron:build:win
```

#### Linux
```bash
npm run electron:build:linux
```

## 📁 Структура проекта

```
/
├── electron/
│   ├── main.cjs          # Основной процесс Electron
│   ├── preload.cjs       # Preload скрипт для безопасности
│   └── entitlements.mac.plist # Права доступа для macOS
├── client/               # React фронтенд
├── server/               # Express.js бэкенд
├── shared/               # Общие типы и схемы
├── electron-builder.json # Конфигурация сборки
└── build-mac.sh         # Скрипт сборки для macOS
```

## ⚙️ Конфигурация

### Переменные окружения
Создайте файл `.env` в корне проекта:

```env
# База данных
DATABASE_URL=postgresql://localhost:5432/aircoder_dev

# OpenAI API
OPENAI_API_KEY=your_openai_api_key

# Google OAuth (опционально)
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret

# Секретный ключ сессии
SESSION_SECRET=your_session_secret

# Порт приложения
PORT=3000
```

### База данных
```bash
# Создание базы данных PostgreSQL
createdb aircoder_dev

# Применение схемы
npm run db:push
```

## 🖥️ Особенности Electron версии

### Преимущества
- ✅ Нативное приложение для macOS/Windows/Linux
- ✅ Работает без браузера
- ✅ Интеграция с системным меню
- ✅ Горячие клавиши (Cmd+N, Cmd+S, и т.д.)
- ✅ Автономная работа
- ✅ Лучшая производительность

### Системные требования
- **macOS**: 10.14 или новее
- **Windows**: Windows 10 или новее
- **Linux**: Ubuntu 18.04 или эквивалент
- **RAM**: Минимум 4GB, рекомендуется 8GB
- **Место на диске**: ~500MB для установки

## 🔧 Разработка

### Отладка
```bash
# Запуск с инструментами разработчика
npm run electron:dev
```

### Горячие клавиши
- `Cmd+R` / `Ctrl+R` - Перезагрузка
- `Cmd+Shift+R` / `Ctrl+Shift+R` - Принудительная перезагрузка
- `F12` - Инструменты разработчика
- `Cmd+Q` / `Ctrl+Q` - Выход из приложения

### Архитектура
1. **Главный процесс** (`main.cjs`) - управляет окнами и системными функциями
2. **Процесс рендеринга** - отображает веб-интерфейс
3. **Preload скрипт** - безопасный мост между процессами
4. **Express сервер** - запускается автоматически внутри приложения

## 📦 Сборка и распространение

### Файлы сборки
После выполнения `npm run electron:build:mac` создаются:
- `dist-electron/AirCoder-1.0.0.dmg` - Установщик для macOS
- `dist-electron/mac/AirCoder.app` - Приложение для macOS
- `dist-electron/AirCoder-1.0.0-mac.zip` - Архив приложения

### Подписание кода (macOS)
Для распространения через Mac App Store или избежания предупреждений Gatekeeper:

```bash
# Установка сертификата разработчика
# Затем обновите electron-builder.json с вашими данными
```

## 🐛 Устранение неполадок

### Проблемы с запуском
1. Убедитесь, что PostgreSQL запущен
2. Проверьте переменные окружения в `.env`
3. Убедитесь, что порт 3000 свободен

### Проблемы со сборкой
1. Очистите кэш: `rm -rf node_modules dist dist-electron && npm install`
2. Проверьте права доступа к файлам
3. Убедитесь, что все зависимости установлены

### Логи
Логи Electron приложения можно найти в:
- **macOS**: `~/Library/Logs/AirCoder/`
- **Windows**: `%USERPROFILE%\AppData\Roaming\AirCoder\logs\`
- **Linux**: `~/.config/AirCoder/logs/`

## 🤝 Вклад в проект

1. Форкните репозиторий
2. Создайте ветку для новой функции
3. Внесите изменения
4. Протестируйте в Electron
5. Создайте Pull Request

## 📄 Лицензия

MIT License - см. файл LICENSE для подробностей.

---

**Создано с ❤️ командой AirCoder**
