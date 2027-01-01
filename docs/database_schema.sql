-- EV Smart AI – Normalized MySQL 8.0 Database Schema
-- Charset: utf8mb4 for full English + 9 Indic Unicode scripts support

CREATE DATABASE IF NOT EXISTS ev_smart_ai
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE ev_smart_ai;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(180) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role VARCHAR(30) NOT NULL DEFAULT 'customer',
  preferred_language VARCHAR(40) NOT NULL DEFAULT 'English',
  vehicle_model VARCHAR(100) NULL,
  is_active TINYINT(1) NOT NULL DEFAULT 1,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX ix_users_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS ticket_categories (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL UNIQUE,
  description VARCHAR(255) NULL,
  sla_hours INT NOT NULL DEFAULT 24,
  INDEX ix_ticket_categories_name (name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS conversations (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NULL,
  title VARCHAR(200) NOT NULL DEFAULT 'New EV Support Chat',
  language VARCHAR(40) NOT NULL DEFAULT 'English',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX ix_conversations_user_id (user_id),
  CONSTRAINT fk_conversations_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS messages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  conversation_id INT NOT NULL,
  sender VARCHAR(20) NOT NULL,
  original_text TEXT NOT NULL,
  language VARCHAR(40) NOT NULL DEFAULT 'English',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX ix_messages_conversation_id (conversation_id),
  CONSTRAINT fk_messages_conversation FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS model_predictions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  message_id INT NOT NULL UNIQUE,
  predicted_category VARCHAR(100) NOT NULL,
  predicted_priority VARCHAR(30) NOT NULL,
  predicted_sentiment VARCHAR(30) NOT NULL,
  detected_language VARCHAR(40) NOT NULL,
  category_confidence FLOAT NOT NULL DEFAULT 0.0,
  priority_confidence FLOAT NOT NULL DEFAULT 0.0,
  sentiment_confidence FLOAT NOT NULL DEFAULT 0.0,
  overall_confidence FLOAT NOT NULL DEFAULT 0.0,
  status VARCHAR(40) NOT NULL DEFAULT 'ok',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX ix_model_predictions_category (predicted_category),
  INDEX ix_model_predictions_priority (predicted_priority),
  INDEX ix_model_predictions_sentiment (predicted_sentiment),
  INDEX ix_model_predictions_language (detected_language),
  CONSTRAINT fk_predictions_message FOREIGN KEY (message_id) REFERENCES messages(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS support_tickets (
  id INT AUTO_INCREMENT PRIMARY KEY,
  ticket_code VARCHAR(32) NOT NULL UNIQUE,
  user_id INT NULL,
  conversation_id INT NULL,
  category_id INT NULL,
  subject VARCHAR(200) NOT NULL,
  description TEXT NOT NULL,
  category VARCHAR(100) NOT NULL,
  priority VARCHAR(30) NOT NULL DEFAULT 'Medium',
  sentiment VARCHAR(30) NOT NULL DEFAULT 'Neutral',
  language VARCHAR(40) NOT NULL DEFAULT 'English',
  status VARCHAR(30) NOT NULL DEFAULT 'Open',
  confidence FLOAT NOT NULL DEFAULT 0.0,
  admin_notes TEXT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX ix_tickets_code (ticket_code),
  INDEX ix_tickets_category (category),
  INDEX ix_tickets_priority (priority),
  INDEX ix_tickets_language (language),
  INDEX ix_tickets_status_priority (status, priority),
  CONSTRAINT fk_tickets_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
  CONSTRAINT fk_tickets_conversation FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE SET NULL,
  CONSTRAINT fk_tickets_category FOREIGN KEY (category_id) REFERENCES ticket_categories(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
