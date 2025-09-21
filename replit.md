# Overview

**Coder AirLab** - это мощная web-based IDE (Integrated Development Environment), построенная на React и Express. Приложение предоставляет полнофункциональные возможности редактирования кода, управления проектами, организации файлов и AI-ассистирования.

## Главный AI Агент
В основе системы лежит **главный AI агент приложения Coder AirLab** - автономный помощник с полными системными возможностями:
- Создание, изменение, удаление файлов и проектов
- Выполнение системных команд и установка пакетов
- Доступ к интернету для загрузки ресурсов
- Интерактивное выполнение кода (Python, JavaScript, TypeScript)
- Управление базами данных и интеграциями

## Проекты в системе
Текущие активные проекты, создаваемые и управляемые главным агентом:
- **Видеоанализатор** - специализированный проект для анализа видеофайлов с использованием multimodal AI (GPT-4o)

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
The frontend uses React with TypeScript and is built using Vite as the build tool. The UI leverages shadcn/ui components built on top of Radix UI primitives, providing a consistent and accessible design system. The application uses Wouter for client-side routing and TanStack Query for state management and API communication.

**Key Components:**
- **IDE Layout**: Main IDE interface with header bar, sidebar, editor tabs, Monaco code editor, and bottom panel
- **Authentication Flow**: Integrated with Replit's OpenID Connect authentication system
- **Project Management**: Context-based project and file management with React Query for caching
- **AI Integration**: Built-in AI assistant for code help and suggestions

**Styling**: Uses Tailwind CSS with a dark theme-focused design system and CSS custom properties for theming.

## Backend Architecture
The backend is built with Express.js and follows a service-oriented architecture pattern. It provides RESTful APIs for project management, file operations, and AI chat functionality.

**Core Services:**
- **Authentication Service**: Implements Replit OAuth using Passport.js with OpenID Connect
- **Storage Layer**: Abstracted storage interface for database operations with Drizzle ORM
- **Project Management**: CRUD operations for projects, files, and collaborators
- **AI Integration**: OpenAI GPT integration for code assistance

**Database Schema**: PostgreSQL with tables for users, projects, project files, collaborators, and sessions.

## Data Storage
Uses PostgreSQL as the primary database with Drizzle ORM for type-safe database operations. The database includes:
- User management (required for Replit auth)
- Project organization with ownership and collaboration
- File system representation with hierarchical structure
- Session storage for authentication state

## Authentication & Authorization
Implements Replit's OpenID Connect authentication flow using Passport.js. Session management uses PostgreSQL-backed sessions with express-session. The system enforces project ownership and collaboration permissions at the API level.

## Development Environment
Configured for Replit deployment with development-specific tooling including runtime error overlays, cartographer integration, and dev banners. Uses ESM modules throughout and TypeScript for type safety.

# Recent Changes

## AI Agent Functionality (September 13, 2025)
- ✅ **Fixed AI Agent File Creation**: AI агент теперь может реально создавать файлы через AGENT_ACTION команды
- ✅ **Database Architecture**: Исправлена foreign key constraint ошибка в agent_actions таблице
- ✅ **Real-time UI Updates**: Файлы отображаются в интерфейсе сразу после создания AI агентом
- ✅ **Command Parsing**: Добавлен автоматический парсинг [AGENT_ACTION] блоков в AI ответах
- ✅ **Chat Management**: Автоматическое создание ai_chat записей для agent actions

# External Dependencies

## Database
- **Neon Database**: PostgreSQL serverless database using `@neondatabase/serverless`
- **Drizzle ORM**: Type-safe database operations with schema management
- **Session Storage**: PostgreSQL-backed sessions using `connect-pg-simple`

## Authentication
- **Replit OAuth**: OpenID Connect integration for user authentication
- **Passport.js**: Authentication middleware with OpenID Connect strategy

## AI Services
- **OpenAI API**: GPT integration for autonomous code assistance and file operations

## Frontend Libraries
- **React**: UI framework with TypeScript support
- **Vite**: Build tool and development server
- **TanStack Query**: Server state management and caching
- **shadcn/ui + Radix UI**: Component library for consistent UI
- **Tailwind CSS**: Utility-first CSS framework
- **Wouter**: Lightweight client-side routing

## Development Tools
- **Monaco Editor**: Code editor integration (referenced but not yet implemented)
- **Replit Development Plugins**: Runtime error modal, cartographer, and dev banner
- **ESBuild**: Backend bundling for production builds