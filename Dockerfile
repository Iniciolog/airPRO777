# Multi-stage Dockerfile for optimized image size

# Stage 1: Build stage
FROM node:20-alpine AS builder

# Set working directory
WORKDIR /app

# Copy package files for dependency installation
COPY package*.json ./

# Install all dependencies (including devDependencies for build)
RUN npm ci --no-audit --no-fund

# Copy source code
COPY . .

# Build the application
RUN npm run build

# Stage 2: Production stage
FROM node:20-alpine AS production

# Install curl for health checks
RUN apk add --no-cache curl

# Create app directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Copy built application and shared files from builder stage
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/shared ./shared

# Install only production dependencies, remove unnecessary packages, and clean up
RUN npm ci --omit=dev --omit=optional --no-audit --no-fund \
    && rm -rf node_modules/electron* \
    && rm -rf node_modules/@types* \
    && rm -rf node_modules/typescript \
    && rm -rf node_modules/vite \
    && rm -rf node_modules/@vitejs \
    && rm -rf node_modules/drizzle-kit \
    && rm -rf node_modules/tsx \
    && rm -rf node_modules/esbuild \
    && find dist/public -name "*.map" -delete 2>/dev/null || true \
    && find . -name "*.ts" -not -path "./dist/*" -delete 2>/dev/null || true \
    && rm -rf .vite/ \
    && npm prune --omit=dev --omit=optional \
    && npm cache clean --force \
    && rm -rf /tmp/* /var/tmp/* 2>/dev/null || true

# Create non-root user for security
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nodejs -u 1001

# Change ownership of app directory
RUN chown -R nodejs:nodejs /app

# Switch to non-root user
USER nodejs

# Expose port
EXPOSE 5000

# Health check - Use PORT environment variable for Cloud Run compatibility
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:${PORT:-5000}/ || exit 1

# Start the application
CMD ["node", "dist/index.js"]